import os
from functools import wraps

from flask import Flask, redirect, render_template, request, session, url_for

from data_fetcher import fetch_dam_data
from alert_service import calculate_mean, check_and_alert
from live_rainfall_fetch import get_rainfall_data
from auth import create_user, init_db, verify_user

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret-change-me")

AJI_URL = "https://guj-nwrws.gujarat.gov.in/showpage.aspx?contentid=4133&lang=english"
MACHCHHU_URL = "https://guj-nwrws.gujarat.gov.in/showpage.aspx?contentid=1572&lang=English"


def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get("user"):
            return redirect(url_for("login"))
        return fn(*args, **kwargs)

    return wrapper


@app.route("/register", methods=["GET", "POST"])
def register():
    error = ""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        password2 = request.form.get("password2", "")

        if not username:
            error = "Username is required."
        elif len(password) < 6:
            error = "Password must be at least 6 characters."
        elif password != password2:
            error = "Passwords do not match."
        else:
            ok = create_user(username, password)
            if ok:
                session["user"] = username
                return redirect(url_for("dashboard"))
            error = "Username already exists."

    return render_template("register.html", error=error)


@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if verify_user(username, password):
            session["user"] = username
            return redirect(url_for("dashboard"))
        error = "Invalid username or password."

    return render_template("login.html", error=error)


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


@app.route("/")
@login_required
def dashboard():
    aji = fetch_dam_data(AJI_URL)
    machchhu= fetch_dam_data(MACHCHHU_URL)

    mean_vals = calculate_mean(aji, machchhu)

    # Demo current values
    current_vals = {
        "area": mean_vals["area"] * 0.45,
        "gross": mean_vals["gross"] * 0.40,
        "effective": mean_vals["effective"] * 0.42
    }

    status = check_and_alert(aji, machchhu, mean_vals, current_vals)

    return render_template(
        "dashboard.html",
        aji=aji,
        machchhu=machchhu,
        mean=mean_vals,
        current=current_vals,
        status=status
    )


@app.route("/predict", methods=["GET", "POST"])
@login_required
def predict():
    rainfall = drought = water = irrigation = ""

    if request.method == "POST":
        temp = float(request.form["temperature"])
        _humidity = float(request.form["humidity"])  # kept for UI parity
        reservoir = float(request.form["reservoir"])
        soil = float(request.form["soil"])

        rajkot_rain, morbi_rain = get_rainfall_data()
        rainfall = round((rajkot_rain + morbi_rain) / 2, 2)

        if rainfall < 20:
            drought = "⚠️ High Drought Risk"
        elif rainfall < 40:
            drought = "⚠️ Moderate Drought Risk"
        else:
            drought = "✅ No Drought Risk"

        water = "🚨 Critical" if reservoir < 30 else "⚠️ Moderate" if reservoir < 60 else "✅ Sufficient"
        irrigation = "💧 Irrigate Now" if soil < 30 else "⏳ Irrigate Later" if soil < 60 else "🚫 Not Needed"

    return render_template(
        "predict.html",
        rainfall=rainfall,
        drought=drought,
        water=water,
        irrigation=irrigation,
        user=session.get("user"),
    )


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
