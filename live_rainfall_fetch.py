import re
from io import BytesIO

import pdfplumber
import requests

# Source: GSDMA daily rainfall PDF (URL changes periodically).
# If this specific PDF expires, the fetch will fail gracefully and return 0.0 values.
PDF_URL = "http://www.gsdma.org/uploads/Rainfall/24hrsrainfalldatadt07092025111024636.09.07.2025.pdf"


def _extract_last_number(line: str):
    numbers = re.findall(r"\d+\.\d+|\d+", line)
    if numbers:
        return float(numbers[-1])
    return None


def get_rainfall_data():
    """
    Returns (rajkot_mm, morbi_mm) as floats.
    Falls back to (0.0, 0.0) if live data cannot be fetched/parsed.
    """
    try:
        response = requests.get(PDF_URL, timeout=15)
        response.raise_for_status()
        pdf_file = BytesIO(response.content)

        rajkot = None
        morbi = None

        with pdfplumber.open(pdf_file) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if not text:
                    continue

                for line in text.split("\n"):
                    lower = line.lower()

                    if "rajkot" in lower and rajkot is None:
                        rajkot = _extract_last_number(line)

                    if "morbi" in lower and morbi is None:
                        morbi = _extract_last_number(line)

        return float(rajkot or 0.0), float(morbi or 0.0)
    except Exception:
        return 0.0, 0.0

