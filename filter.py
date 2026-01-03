from urllib.parse import urlparse

# BLACKLIST: Aggregators, Social Media, and SHOPS
BLACKLIST = [
    "pinterest", "tumblr", "weheartit", "twitter", "x.com", "facebook", 
    "instagram", "reddit", "wallpaper", "fandom", "favim", "youtube", 
    "tiktok", "aminoapps", "zerochan", 
    # SHOPPING SITES (The "Sunglasses" fix)
    "amazon", "ebay", "aliexpress", "etsy", "shein", "walmart", "temu", 
    "shop", "store", "buy", "price", "product", "dhgate", "alibaba", 
    "shopee", "mercari", "costco", "target", "wayfair"
]

# WHITELIST: Creators and Portfolios
WHITELIST = [
    "artstation.com", "behance.net", "deviantart.com", "pixiv.net", 
    "dribbble.com", "500px.com", "flickr.com", "vimeo.com", "carbonmade.com"
]

def filter_results(matches):
    candidates = []
    print(f"[*] Filtering {len(matches)} raw matches...")

    for match in matches:
        link = match.get("link", "")
        title = match.get("title", "")
        source = match.get("source", "")
        
        if not link: continue
        
        domain = urlparse(link).netloc.lower()
        
        # 1. SKIP junk and shops
        if any(bad in domain for bad in BLACKLIST):
            continue

        # 2. SCORE the result
        score = 0
        is_priority = False
        
        # Bonus for Portfolio sites
        if any(site in domain for site in WHITELIST):
            score += 50
            is_priority = True
        
        # Bonus for "Blog" style content
        if "blog" in link or "article" in link or "project" in link:
            score += 20
            
        # Heavy Penalty for shopping words in Title (just in case domain isn't blacklisted)
        if "buy" in title.lower() or "price" in title.lower() or "sale" in title.lower():
            score -= 50

        # Only keep good candidates
        if score >= 0:
            candidates.append({
                "title": title,
                "link": link,
                "source": source,
                "score": score,
                "is_priority": is_priority
            })

    # Sort candidates
    candidates.sort(key=lambda x: x['score'], reverse=True)
    return candidates