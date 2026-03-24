# Scrapes Google to check for:

# Job postings

# Company info

# Resume presence

# scraping/google_search.py

import requests

GOOGLE_API_KEY = "AIzaSyBrH4Frcb9GkQQsEwWUGcefphy_Rlhml-I"
SEARCH_ENGINE_ID = "0003deb1c5f6f424e"

def google_search(query):
    url = f"https://www.googleapis.com/customsearch/v1"
    params = {
        "key": GOOGLE_API_KEY,
        "cx": SEARCH_ENGINE_ID,
        "q": query
    }

    response = requests.get(url, params=params)
    results = response.json()

    if "items" not in results:
        return []

    return [item["link"] for item in results["items"]]
