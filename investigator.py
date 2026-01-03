import requests
import json

# ---------------------------------------------------------
# PASTE YOUR KEY HERE
# ---------------------------------------------------------
API_KEY = "215989adb3b20e429e1f9d952a640ccd0bece0c705e928e18b004c5ca62a3a5b"
# ---------------------------------------------------------

def reverse_search_image(image_url):
    print(f"[*] Asking Google Lens about: {image_url} ...")
    
    # We use the direct API URL for maximum stability
    endpoint = "https://serpapi.com/search"
    
    params = {
        "api_key": API_KEY,
        "engine": "google_lens",
        "url": image_url,  # Sending the Pinterest URL directly
        "hl": "en",
        "country": "us"
    }

    try:
        # standard GET request
        response = requests.get(endpoint, params=params)
        
        # Check for HTTP errors (like 401 Unauthorized or 404)
        if response.status_code != 200:
            print(f"[-] API Error: Status {response.status_code}")
            print(f"[-] Details: {response.text}")
            return []

        results = response.json()
        
        # Check for API-specific errors
        if "error" in results:
            print(f"[-] SerpApi Error: {results['error']}")
            # If the error is about "URL not found", it means Pinterest blocked Google.
            return []

        # Extract Matches
        matches = []
        if "visual_matches" in results:
            matches = results["visual_matches"]
            print(f"[+] Google found {len(matches)} visual matches.")
        else:
            print("[-] Google found no matches (Image might be blocked by Pinterest).")

        return matches

    except Exception as e:
        print(f"[-] Critical Error: {e}")
        return []

if __name__ == "__main__":
    # Test with the Python logo (Guaranteed to work)
    test_url = "https://www.python.org/static/community_logos/python-logo-master-v3-TM.png"
    reverse_search_image(test_url)