import os
import time
import sys
from curl_cffi import requests
from bs4 import BeautifulSoup

BOT_TOKEN = "8776523393:AAFVI5NZQe82J6xEbbyUiVPq5qzzxFZtSxU"
CHAT_ID = "8642714992"

def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message, "parse_mode": "Markdown"}
    try:
        requests.post(url, json=payload, timeout=10)
    except Exception as e:
        print("Telegram Send Error:", e)
        sys.stdout.flush()

OFFICIAL_WEBSITES = [
    {"name": "KEA (ಕರ್ನಾಟಕ ಪರೀಕ್ಷಾ ಪ್ರಾಧಿಕಾರ)", "url": "https://cetonline.karnataka.gov.in/kea/", "base_url": "https://cetonline.karnataka.gov.in/kea/"},
    {"name": "KPSC (ಕರ್ನಾಟಕ ಲೋಕಸೇವಾ ಆಯೋಗ)", "url": "https://kpsc.karnataka.gov.in/notifications/kn", "base_url": "https://kpsc.karnataka.gov.in"},
    {"name": "India Post GDS (ಅಂಚೆ ಇಲಾಖೆ)", "url": "https://indiapostgdsonline.gov.in/", "base_url": "https://indiapostgdsonline.gov.in/"},
    {"name": "KSP (ಕರ್ನಾಟಕ ಪೊಲೀಸ್ ನೇಮಕಾತಿ)", "url": "https://ksp-recruitment.in/", "base_url": "https://ksp-recruitment.in/"},
    {"name": "KSRTC (ಕರ್ನಾಟಕ ರಸ್ತೆ ಸಾರಿಗೆ ನಿಗಮ)", "url": "https://ksrtc.karnataka.gov.in/", "base_url": "https://ksrtc.karnataka.gov.in"},
    {"name": "High Court of Karnataka Recruitment", "url": "https://karnatakajudiciary.kar.nic.in/recruitment.php", "base_url": "https://karnatakajudiciary.kar.nic.in"},
    {"name": "SSC (ಕೇಂದ್ರ ಸಿಬ್ಬಂದಿ ನೇಮಕಾತಿ)", "url": "https://ssc.gov.in/", "base_url": "https://ssc.gov.in/"},
    {"name": "IBPS (ಬ್ಯಾಂಕಿಂಗ್ ನೇಮಕಾತಿ)", "url": "https://www.ibps.in/", "base_url": "https://www.ibps.in/"},
    {"name": "UPSC (ಕೇಂದ್ರ ನಾಗರಿಕ ಸೇವೆಗಳು)", "url": "https://upsc.gov.in/examinations/notifications", "base_url": "https://upsc.gov.in"},
    {"name": "RRB (ರೈಲ್ವೆ ನೇಮಕಾತಿ ಮಂಡಳಿ)", "url": "https://www.rrbbnc.gov.in/", "base_url": "https://www.rrbbnc.gov.in"},
    {"name": "National Career Service", "url": "https://www.ncs.gov.in/", "base_url": "https://www.ncs.gov.in"}
]

seen_links = set()

def check_all_official_websites():
    print("🔍 ಎಲ್ಲಾ ಆಫೀಶಿಯಲ್ ವೆಬ್‌ಸೈಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತಿದೆ...")
    sys.stdout.flush()

    for site in OFFICIAL_WEBSITES:
        try:
            print(f"🔄 ಪರಿಶೀಲಿಸಲಾಗುತ್ತಿದೆ: {site['name']}...")
            sys.stdout.flush()

            # Using impersonate="chrome120" to bypass Cloudflare and Geo-blocks
            response = requests.get(site["url"], impersonate="chrome120", timeout=12, verify=False)
            
            if response.status_code != 200:
                print(f"⚠️ {site['name']} - Response Status: {response.status_code}")
                sys.stdout.flush()
                continue

            soup = BeautifulSoup(response.text, 'html.parser')
            found_count = 0

            for link in soup.find_all('a', href=True):
                text = link.text.strip()
                href = link['href']

                keywords = ["recruitment", "notification", "ನೇಮಕಾತಿ", "gds", "ksp", "ksrtc", "kpsc", "apply", "2026", "post", "upsc", "rrb", "job"]

                if any(kw in text.lower() for kw in keywords) and len(text) > 5:
                    if href.startswith("http"):
                        full_link = href
                    elif href.startswith("/"):
                        full_link = site["base_url"].rstrip("/") + href
                    else:
                        full_link = site["base_url"].rstrip("/") + "/" + href

                    if full_link not in seen_links:
                        seen_links.add(full_link)
                        found_count += 1

                        msg = (
                            f"🚨 *ಆಫೀಶಿಯಲ್ ಅಪ್‌ಡೇಟ್ ಬಂದಿದೆ!*\n\n"
                            f"📌 *ಮೂಲ [{site['name']}]:* {text}\n\n"
                            f"🔗 *ಲಿಂಕ್:* {full_link}\n\n"
                            f"⚡ _ತಕ್ಷಣ ನಿನ್ನ ಬ್ಲಾಗ್‌ನಲ್ಲಿ ಪಬ್ಲಿಷ್ ಮಾಡು!_"
                        )
                        print(f"🟩 ಹೊಸ ಅಪ್‌ಡೇಟ್ ಸಿಕ್ಕಿದೆ [{site['name']}]: {text[:35]}...")
                        sys.stdout.flush()
                        send_telegram_message(msg)

            if found_count == 0:
                print(f"🟩 {site['name']} ಪರಿಶೀಲನೆ ಪೂರ್ಣಗೊಂಡಿದೆ.")
                sys.stdout.flush()

        except Exception as e:
            print(f"⚠️ {site['name']} ಪರಿಶೀಲಿಸುವಾಗ ತೊಂದರೆ: {e}")
            sys.stdout.flush()

        time.sleep(0.5)

    print("\n✅ ಎಲ್ಲಾ ವೆಬ್‌ಸೈಟ್‌ಗಳ ತಪಾಸಣೆ ಯಶಸ್ವಿಯಾಗಿ ಮುಗಿದಿದೆ!")
    sys.stdout.flush()

if __name__ == "__main__":
    check_all_official_websites()
