"""
Stage 8 — Third-Party Libraries
Run:
  python3 -m venv .venv
  source .venv/bin/activate
  pip install -r 08_libraries/requirements.txt
  python3 08_libraries/01_requests_demo.py
"""

import requests

# GitHub public API — no auth needed
resp = requests.get("https://api.github.com/users/torvalds")
resp.raise_for_status()
data = resp.json()

print(f"Name:       {data['name']}")
print(f"Public repos: {data['public_repos']}")
print(f"Followers:   {data['followers']}")


# --- TODO 1 ---
# Fetch https://api.github.com/users/<YOUR_USERNAME> and print your bio.

# --- TODO 2 (Mini-project: Weather CLI) ---
# Use https://open-meteo.com/ (no API key) to fetch current weather for a city.
# Steps:
#   1. Geocode city name -> lat/lon using their geocoding endpoint.
#   2. Call the forecast endpoint with lat/lon.
#   3. Print temperature & weather code in a pretty format (use `rich` if you like).
