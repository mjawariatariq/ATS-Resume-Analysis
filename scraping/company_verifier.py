# Verifies if a company exists or is fake.

# May use databases or 3rd-party APIs.

# scraping/company_verifier.py

import requests
from bs4 import BeautifulSoup

def verify_from_company_site(company_url, name):
    try:
        res = requests.get(company_url, timeout=10)
        soup = BeautifulSoup(res.text, 'html.parser')
        text = soup.get_text().lower()
        return name.lower() in text
    except:
        return False
