import re

url = input("URL: ").strip()

matches = re.search(r"^https?://(?:www\.)?twitter\.com/([a-z0-9]+)$", url, re.IGNORECASE)
if matches:
    print(f"username: ", matches.group(1))