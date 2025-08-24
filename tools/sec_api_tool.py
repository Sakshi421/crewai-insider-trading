import json
import requests
from config.settings import SEC_API_KEY

class SECDataCollector:
    """
    Collect SEC filings from API if available.
    If API fails, load sample data automatically from creators.json.
    """

    def __init__(self, data_file="sample_data/creators.json", use_api=True):
        self.data_file = data_file
        self.use_api = use_api
        self.api_url = "https://api.sec-api.io/search"

    def collect_filings(self, ticker="AAPL", form_types=["4"], size=20):
        data = []

        # Try API first
        if self.use_api and SEC_API_KEY:
            headers = {
                "Authorization": f"Bearer {SEC_API_KEY}",
                "Content-Type": "application/json"
            }
            query_string = f'ticker:{ticker} AND formType:"{",".join(form_types)}"'
            payload = {
                "query": {"query_string": {"query": query_string}},
                "from": "0",
                "size": str(size)
            }

            print("[DEBUG] POST URL:", self.api_url)
            print("[DEBUG] Headers:", headers)
            print("[DEBUG] Payload:", payload)

            try:
                response = requests.post(self.api_url, headers=headers, json=payload)
                print("[DEBUG] Status code:", response.status_code)
                print("[DEBUG] Response (first 200 chars):", response.text[:200])
                response.raise_for_status()
                data = response.json().get("data", [])
                print(f"[DEBUG] Fetched {len(data)} filings from SEC API")
            except requests.exceptions.RequestException as e:
                print(f"[ERROR] SEC API request failed: {e}")
                print("[INFO] Falling back to sample data...")

        # Load sample data if API fails
        if not data:
            try:
                with open(self.data_file, "r") as f:
                    sample_data = json.load(f)
                data = sample_data[:size]
                print(f"[INFO] Loaded {len(data)} filings from creators.json for demonstration.")
            except Exception as e:
                print(f"[ERROR] Failed to load sample filings: {e}")

        return data




