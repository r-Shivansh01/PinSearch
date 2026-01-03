from playwright.sync_api import sync_playwright

def get_pinterest_image(url):
    print(f"[*] Opening: {url}")
    
    with sync_playwright() as p:
        # We can go back to headless=True (invisible) now
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        try:
            # Load the page
            page.goto(url, wait_until="domcontentloaded", timeout=60000)
            
            print("[*] Page loaded. Searching metadata...")

            # STRATEGY CHANGE:
            # Instead of looking for the visible image on screen, 
            # we look for the "Open Graph" meta tag in the HTML head.
            # This is what Facebook/Twitter use to show previews.
            image_url = page.locator('meta[property="og:image"]').get_attribute("content")
            
            if image_url:
                print(f"[+] Image Found: {image_url}")
                return image_url
            else:
                print("[-] Could not find image in metadata.")
                return None

        except Exception as e:
            print(f"[-] Error: {e}")
            return None
        finally:
            browser.close()

if __name__ == "__main__":
    test_url = "https://in.pinterest.com/pin/382102349652288308/" 
    get_pinterest_image(test_url)