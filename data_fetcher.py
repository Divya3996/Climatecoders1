import requests
from bs4 import BeautifulSoup

def fetch_dam_data(url):
    try:
        response = requests.get(url, timeout=15)
        soup = BeautifulSoup(response.text, "html.parser")
        text = soup.get_text(" ", strip=True)

        def extract(label):
            try:
                idx = text.lower().index(label.lower())
                value = text[idx:].split()[len(label.split())]
                return float(value)
            except:
                return 0.0

        return {
            "area": extract("Area at full reservoir level"),
            "gross": extract("Gross storage capacity"),
            "effective": extract("Effective storage capacity")
        }

    except:
        return {"area": 0, "gross": 0, "effective": 0}
