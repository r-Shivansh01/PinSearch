import sys
import requests

# Import our custom modules
import extractor
import investigator
import filter

def main():
    print("------------------------------------------------")
    print("   PINTEREST REVERSE SEARCH TOOL (CV Project)   ")
    print("------------------------------------------------")

    # 1. Get User Input
    pinterest_url = input("[?] Paste Pinterest URL: ").strip()
    if not pinterest_url:
        print("[-] No URL provided. Exiting.")
        return

    # 2. Extract Image URL (Using Module 1)
    print("\n--- STEP 1: EXTRACTING IMAGE ---")
    image_url = extractor.get_pinterest_image(pinterest_url)
    
    if not image_url:
        print("[-] Failed to extract image. Exiting.")
        return

    # 3. Reverse Search (Using Module 2)
    print("\n--- STEP 2: REVERSE SEARCHING ---")
    # NOTE: You need to make sure your investigator.py has your API Key saved in it!
    # OR you can pass it here if you modified the function to accept it.
    # We will assume you hardcoded it in investigator.py for now.
    
    matches = investigator.reverse_search_image(image_url)
    
    if not matches:
        print("[-] No matches found. Google might be blocked or image is unique.")
        print("[-] Try running the script again with a different pin.")
        return

    # 4. Filter Results (Using Module 3)
    print("\n--- STEP 3: FILTERING SOURCES ---")
    candidates = filter.filter_results(matches)

    # 5. Display Final Results
    print("\n" + "="*40)
    print("       TOP POSSIBLE ORIGINAL SOURCES")
    print("="*40)
    
    found_good_source = False
    
    for i, item in enumerate(candidates[:5]): # Show top 5
        score = item['score']
        source = item['source']
        link = item['link']
        
        # Visual markers for good sources
        prefix = "[BEST]" if item['is_priority'] else f"[{i+1}]"
        
        print(f"{prefix} Source: {source}")
        print(f"    Link: {link}")
        print(f"    Confidence Score: {score}")
        print("-" * 30)
        
        if item['is_priority']:
            found_good_source = True

    if not found_good_source:
        print("[!] Warning: No 'High Authority' portfolios (ArtStation, Behance) found.")
        print("[!] The original source might be a personal blog or obscure site.")

if __name__ == "__main__":
    main()