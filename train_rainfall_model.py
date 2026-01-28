"""
Optional: Train a simple rainfall model (demo).

Run:
  python train_rainfall_model.py
"""

import pickle

import pandas as pd
from sklearn.linear_model import LinearRegression


def main():
    data = pd.read_csv("data/rainfall_data.csv")
    X = data[["temperature", "humidity"]]
    y = data["rainfall"]

    model = LinearRegression()
    model.fit(X, y)

    with open("rainfall_model.pkl", "wb") as f:
        pickle.dump(model, f)

    print("Rainfall model trained and saved to rainfall_model.pkl")


if __name__ == "__main__":
    main()

