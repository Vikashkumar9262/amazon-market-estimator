import requests
from bs4 import BeautifulSoup
import re

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "en-US,en;q=0.9",
}


def extract_bsr(product_url):
    try:
        response = requests.get(product_url, headers=HEADERS, timeout=10)

        if response.status_code != 200:
            print("Failed to fetch product page")
            return None

        soup = BeautifulSoup(response.text, "lxml")

        #  Method 1: Look inside product details section
        detail_text = soup.get_text(" ", strip=True)

        match = re.search(r"#([\d,]+)\s+in", detail_text)

        if match:
            bsr = int(match.group(1).replace(",", ""))
            print("BSR found:", bsr)
            return bsr

        #  Method 2: Try alternative selector (more specific)
        bsr_section = soup.select_one("#detailBulletsWrapper_feature_div")

        if bsr_section:
            text = bsr_section.get_text(" ", strip=True)
            match = re.search(r"#([\d,]+)\s+in", text)

            if match:
                bsr = int(match.group(1).replace(",", ""))
                print("BSR found (alt):", bsr)
                return bsr

    except Exception as e:
        print("BSR extraction error:", e)

    print("BSR not found")
    return None