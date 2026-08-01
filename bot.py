import os
from http.server import HTTPServer, BaseHTTPRequestHandler
import threading
import requests
from bs4 import BeautifulSoup
import time
import urllib3
import sys

# SSL Warning ಗಳನ್ನು ಆಫ್ ಮಾಡಲು
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Render Web Port Detect ಮಾಡಲು & Cron-job ಗೆ '200 OK' ನೀಡಲು Web Server
class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(b"Bot is Running Alive and Healthy!")

    # Logs ನಲ್ಲಿ ಪ್ರತಿಸಾರಿ ಗೆಟ್‌ ರಿಕ್ವೆಸ್ಟ್ ಮೆಸೇಜ್ ಪ್ರಿಂಟ್ ಆಗಿ ಲಾಗ್‌ ಸ್ಪ್ಯಾಮ್ ಆಗದಿರಲು ಸೈಲೆಂಟ್ ಮಾಡಲಾಗಿದೆ
    def log_message(self, format, *args):
        return

def run_dummy_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(('0.0.0.0', port), SimpleHTTPRequestHandler)
    print(f"🌐 Web Server started on port {port}")
    sys.stdout.flush()
    server.serve_forever()

# ವೆಬ್ ಸರ್ವರ್ ಅನ್ನು ಹಿನ್ನೆಲೆಯಲ್ಲಿ (Background) ರನ್ ಮಾಡುವುದು
threading.Thread(target=run_dummy_server, daemon=True).start()

# Telegram Bot ವಿವರಗಳು
BOT_TOKEN = "8776523393:AAFVI5NZQe82J6xEbbyUiVPq5qzzxFZtSxU"
CHAT_ID = "8642714992"

def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message
    }
    try:
        requests.post(url, json=payload, verify=False, timeout=10)
    except Exception as e:
        print("Telegram Send Error:", e)
        sys.stdout.flush()

# ಸಂಪೂರ್ಣ ಆಫೀಶಿಯಲ್ ವೆಬ್‌ಸೈಟ್‌ಗಳ ಲಿಸ್ಟ್ (Govt Jobs + Govt Schemes + Tech & Mobiles)
OFFICIAL_WEBSITES = [
    # --- 1. ಕರ್ನಾಟಕ & ಕೇಂದ್ರ ಸರ್ಕಾರದ ಉದ್ಯೋಗ ಸೈಟ್‌ಗಳು ---
    {
        "name": "KEA (ಕರ್ನಾಟಕ ಪರೀಕ್ಷಾ ಪ್ರಾಧಿಕಾರ)",
        "url": "https://cetonline.karnataka.gov.in/kea/",
        "base_url": "https://cetonline.karnataka.gov.in/kea/"
    },
    {
        "name": "KPSC (ಕರ್ನಾಟಕ ಲೋಕಸೇವಾ ಆಯೋಗ)",
        "url": "https://kpsc.karnataka.gov.in/notifications/kn",
        "base_url": "https://kpsc.karnataka.gov.in"
    },
    {
        "name": "India Post GDS (ಅಂಚೆ ಇಲಾಖೆ)",
        "url": "https://indiapostgdsonline.gov.in/",
        "base_url": "https://indiapostgdsonline.gov.in/"
    },
    {
        "name": "KSP (ಕರ್ನಾಟಕ ಪೊಲೀಸ್ ನೇಮಕಾತಿ)",
        "url": "https://ksp-recruitment.in/",
        "base_url": "https://ksp-recruitment.in/"
    },
    {
        "name": "SSC (ಕೇಂದ್ರ ಸಿಬ್ಬಂದಿ ನೇಮಕಾತಿ)",
        "url": "https://ssc.gov.in/",
        "base_url": "https://ssc.gov.in/"
    },
    {
        "name": "IBPS (ಬ್ಯಾಂಕಿಂಗ್ ನೇಮಕಾತಿ)",
        "url": "https://www.ibps.in/",
        "base_url": "https://www.ibps.in/"
    },

    # --- 2. ಕರ್ನಾಟಕ & ಭಾರತ ಸರ್ಕಾರದ ಯೋಜನೆಗಳ (Schemes) ಸೈಟ್‌ಗಳು ---
    {
        "name": "myScheme Portal (ಕೇಂದ್ರ ಮತ್ತು ರಾಜ್ಯ ಯೋಜನೆಗಳು)",
        "url": "https://www.myscheme.gov.in/search",
        "base_url": "https://www.myscheme.gov.in"
    },
    {
        "name": "Seva Sindhu Karnataka (ಸೇವಾ ಸಿಂಧು)",
        "url": "https://sevasindhuservices.karnataka.gov.in/",
        "base_url": "https://sevasindhuservices.karnataka.gov.in"
    },
    {
        "name": "IndiaGov Schemes (ಭಾರತ ಸರ್ಕಾರದ ಯೋಜನೆಗಳು)",
        "url": "https://www.india.gov.in/my-government/schemes",
        "base_url": "https://www.india.gov.in"
    },
    {
        "name": "PIB India (ಸರ್ಕಾರಿ ಪತ್ರಿಕಾ ಪ್ರಕಟಣೆಗಳು/Press Release)",
        "url": "https://pib.gov.in/allNews.aspx",
        "base_url": "https://pib.gov.in"
    },

    # --- 3. ಪ್ರಮುಖ ಮೊಬೈಲ್ ಬ್ರಾಂಡ್ & ಟೆಕ್ ಆಫೀಶಿಯಲ್ ಸೈಟ್‌ಗಳು ---
    {
        "name": "Samsung Newsroom India",
        "url": "https://news.samsung.com/in/",
        "base_url": "https://news.samsung.com"
    },
    {
        "name": "Sangeetha Mobiles Blog",
        "url": "https://www.sangeethamobiles.com/blog/",
        "base_url": "https://www.sangeethamobiles.com"
    },
    {
        "name": "Xiaomi (Mi) Newsroom",
        "url": "https://www.mi.com/global/discover/newsroom",
        "base_url": "https://www.mi.com"
    },
    {
        "name": "OnePlus Newsroom",
        "url": "https://www.oneplus.com/newsroom",
        "base_url": "https://www.oneplus.com"
    },
    {
        "name": "Google Official Blog",
        "url": "https://blog.google/",
        "base_url": "https://blog.google"
    },
    {
        "name": "OpenAI News (ChatGPT)",
        "url": "https://openai.com/news/",
        "base_url": "https://openai.com"
    },
    {
        "name": "Apple Newsroom",
        "url": "https://www.apple.com/newsroom/",
        "base_url": "https://www.apple.com"
    }
]

seen_links = set()

def check_all_official_websites():
    print("\n🔍 ಎಲ್ಲಾ ಆಫೀಶಿಯಲ್ ಸರ್ಕಾರಿ (ಉದ್ಯೋಗ + ಯೋಜನೆಗಳು) ಮತ್ತು ಟೆಕ್ ವೆಬ್‌ಸೈಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತಿದೆ...")
    sys.stdout.flush()
    
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5'
    })

    for site in OFFICIAL_WEBSITES:
        try:
            response = session.get(site["url"], timeout=20, verify=False)
            soup = BeautifulSoup(response.text, 'html.parser')

            found_count = 0
            for link in soup.find_all('a', href=True):
                text = link.text.strip()
                href = link['href']

                # ಉದ್ಯೋಗ, ಸರ್ಕಾರಿ ಯೋಜನೆಗಳು ಹಾಗೂ ಟೆಕ್ ಆಫೀಶಿಯಲ್ ಕೀವರ್ಡ್‌ಗಳು
                keywords = [
                    # Govt Jobs Keywords
                    "recruitment", "notification", "ನೇಮಕಾತಿ", "gds", "ksp", "apply", "2026", "option entry", "post",
                    # Govt Schemes Keywords (ಯೋಜನೆಗಳು)
                    "scheme", "yojana", "ಯೋಜನೆ", "ಅರ್ಜಿ", "ಸೌಲಭ್ಯ", "scholarship", "subsidy", "bhasini", "sih",
                    # Mobile & Tech Keywords
                    "samsung", "galaxy", "mobile", "phone", "launch", "price", "offer", "discount",
                    "ai", "chatgpt", "update", "android", "iphone", "google", "feature", "model", "oneplus", "xiaomi"
                ]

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
                            f"🚨 **ಆಫೀಶಿಯಲ್ ಅಪ್‌ಡೇಟ್ ಬಂದಿದೆ!**\n\n"
                            f"📌 **ಮೂಲ [{site['name']}]:** {text}\n\n"
                            f"🔗 **ಲಿಂಕ್:** {full_link}\n\n"
                            f"⚡ *ತಕ್ಷಣ ನಿನ್ನ ಬ್ಲಾಗ್‌ನಲ್ಲಿ ಪಬ್ಲಿಷ್ ಮಾಡು!*"
                        )
                        print(f"🟩 ಹೊಸ ಆಫೀಶಿಯಲ್ ಅಪ್‌ಡೇಟ್ ಸಿಕ್ಕಿದೆ [{site['name']}]: {text[:35]}...")
                        sys.stdout.flush()
                        send_telegram_message(msg)

            if found_count == 0:
                print(f"🟩 {site['name']} ಚೆಕ್ ಮಾಡಲಾಗಿದೆ.")
                sys.stdout.flush()

        except Exception as e:
            print(f"⚠️ {site['name']} ಪರಿಶೀಲಿಸುವಾಗ ತಾಂತ್ರಿಕ ತೊಂದರೆ (ಮುಂದಿನ ಸುತ್ತಿನಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗುವುದು)")
            sys.stdout.flush()

print("🚀 ಮಲ್ಟಿ-ನಿಚ್ (ಉದ್ಯೋಗ, ಯೋಜನೆಗಳು & ಟೆಕ್) ಬ್ಲಾಗ್ ಅಲರ್ಟ್ ಬಾಟ್ ಲೈವ್ ಆಗಿದೆ!")
sys.stdout.flush()

# 30 ನಿಮಿಷಕ್ಕೊಮ್ಮೆ ಚೆಕ್ ಮಾಡುವ ಲೂಪ್
while True:
    check_all_official_websites()
    print("\n⌛ ಮುಂದಿನ ಚೆಕಿಂಗ್ 30 ನಿಮಿಷಗಳ ನಂತರ ನಡೆಯಲಿದೆ...\n")
    sys.stdout.flush()
    time.sleep(1800)
