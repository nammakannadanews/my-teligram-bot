import os
from http.server import HTTPServer, BaseHTTPRequestHandler
import threading
import requests
from bs4 import BeautifulSoup
import time
import sys
import ssl
from requests.adapters import HTTPAdapter
from urllib3.poolmanager import PoolManager

# Web Server for Render Keep-Alive
class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(b"Bot is Running Alive!")

    def log_message(self, format, *args):
        return

def run_dummy_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(('0.0.0.0', port), SimpleHTTPRequestHandler)
    print(f"🌐 Web Server started on port {port}")
    sys.stdout.flush()
    server.serve_forever()

threading.Thread(target=run_dummy_server, daemon=True).start()

# Custom SSL Adapter to fix CERT_NONE Error
class TLSAdapter(HTTPAdapter):
    def init_poolmanager(self, connections, maxsize, block=False):
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        self.poolmanager = PoolManager(
            num_pools=connections, maxsize=maxsize, block=block, ssl_context=ctx
        )

# Telegram Bot Setup
BOT_TOKEN = "8776523393:AAFVI5NZQe82J6xEbbyUiVPq5qzzxFZtSxU"
CHAT_ID = "8642714992"

def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message, "parse_mode": "Markdown"}
    try:
        requests.post(url, json=payload, timeout=15)
    except Exception as e:
        print("Telegram Send Error:", e)
        sys.stdout.flush()

# Website List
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
    {"name": "National Career Service", "url": "https://www.ncs.gov.in/", "base_url": "https://www.ncs.gov.in"},
    {"name": "LinkedIn Jobs India", "url": "https://in.linkedin.com/jobs/search?keywords=karnataka%20jobs", "base_url": "https://in.linkedin.com"},
    {"name": "TimesJobs", "url": "https://www.timesjobs.com/candidate/job-search.html?from=submit&txtKeywords=bangalore", "base_url": "https://www.timesjobs.com"},
    {"name": "Naukri Official Walk-ins", "url": "https://www.naukri.com/walkin-jobs-in-bangalore", "base_url": "https://www.naukri.com"},
    {"name": "myScheme Portal", "url": "https://www.myscheme.gov.in/search", "base_url": "https://www.myscheme.gov.in"},
    {"name": "Seva Sindhu Karnataka", "url": "https://sevasindhuservices.karnataka.gov.in/", "base_url": "https://sevasindhuservices.karnataka.gov.in"},
    {"name": "Food & Civil Supplies", "url": "https://ahs.karnataka.gov.in/", "base_url": "https://ahs.karnataka.gov.in"},
    {"name": "Kutumba Portal Karnataka", "url": "https://kutumba.karnataka.gov.in/", "base_url": "https://kutumba.karnataka.gov.in"},
    {"name": "SSP Scholarship Portal", "url": "https://ssp.postmatric.karnataka.gov.in/", "base_url": "https://ssp.postmatric.karnataka.gov.in"},
    {"name": "National Scholarship Portal", "url": "https://scholarships.gov.in/", "base_url": "https://scholarships.gov.in"},
    {"name": "PM Kisan Samman Nidhi", "url": "https://pmkisan.gov.in/", "base_url": "https://pmkisan.gov.in"},
    {"name": "KSEAB (SSLC & PUC)", "url": "https://kseab.karnataka.gov.in/", "base_url": "https://kseab.karnataka.gov.in"},
    {"name": "VTU Official", "url": "https://vtu.ac.in/", "base_url": "https://vtu.ac.in"},
    {"name": "IndiaGov Schemes", "url": "https://www.india.gov.in/my-government/schemes", "base_url": "https://www.india.gov.in"},
    {"name": "PIB India", "url": "https://pib.gov.in/allNews.aspx", "base_url": "https://pib.gov.in"},
    {"name": "ವಿಜಯ ಕರ್ನಾಟಕ", "url": "https://vijaykarnataka.com/career/job-news/articlelist/18021115.cms", "base_url": "https://vijaykarnataka.com"},
    {"name": "WhatsApp Official Blog", "url": "https://blog.whatsapp.com/", "base_url": "https://blog.whatsapp.com"},
    {"name": "Samsung Newsroom India", "url": "https://news.samsung.com/in/", "base_url": "https://news.samsung.com"},
    {"name": "Xiaomi (Mi) Newsroom", "url": "https://www.mi.com/global/discover/newsroom", "base_url": "https://www.mi.com"},
    {"name": "OnePlus Newsroom", "url": "https://www.oneplus.com/newsroom", "base_url": "https://www.oneplus.com"},
    {"name": "Realme Newsroom", "url": "https://www.realme.com/in/newsroom", "base_url": "https://www.realme.com"},
    {"name": "Vivo India Newsroom", "url": "https://www.vivo.com/in/about-vivo/news", "base_url": "https://www.vivo.com"},
    {"name": "Motorola India", "url": "https://www.motorola.in/", "base_url": "https://www.motorola.in"},
    {"name": "Google Official Blog", "url": "https://blog.google/", "base_url": "https://blog.google"},
    {"name": "OpenAI News", "url": "https://openai.com/news/", "base_url": "https://openai.com"},
    {"name": "Apple Newsroom", "url": "https://www.apple.com/newsroom/", "base_url": "https://www.apple.com"}
]

seen_links = set()

def create_robust_session():
    session = requests.Session()
    session.mount('https://', TLSAdapter())
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9,kn;q=0.8'
    })
    return session

def check_all_official_websites():
    print("\n🔍 ಎಲ್ಲಾ ಆಫೀಶಿಯಲ್ ವೆಬ್‌ಸೈಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತಿದೆ...")
    sys.stdout.flush()
    
    session = create_robust_session()

    for site in OFFICIAL_WEBSITES:
        try:
            print(f"🔄 ಪರಿಶೀಲಿಸಲಾಗುತ್ತಿದೆ: {site['name']}...")
            sys.stdout.flush()

            response = session.get(site["url"], timeout=20, allow_redirects=True)
            
            if response.status_code not in [200, 301, 302]:
                print(f"⚠️ {site['name']} - Response Code: {response.status_code}")
                sys.stdout.flush()
                time.sleep(3)
                continue

            soup = BeautifulSoup(response.text, 'html.parser')

            found_count = 0
            for link in soup.find_all('a', href=True):
                text = link.text.strip()
                href = link['href']

                keywords = [
                    "recruitment", "notification", "ನೇಮಕಾತಿ", "gds", "ksp", "ksrtc", "kpsc", "apply", "2026", "option entry", "post", "upsc", "rrb", "job", "judiciary",
                    "fresher", "walkin", "interview", "software", "engineer", "hiring", "tcs", "infosys", "wipro", "work from home",
                    "scheme", "yojana", "ಯೋಜನೆ", "ಅರ್ಜಿ", "ಸೌಲಭ್ಯ", "scholarship", "subsidy", "bhasini", "ssp", "nsp", "pmkisan", "ration", "ಪಡಿತರ", "kutumba", "sslc", "puc", "vtu", "result",
                    "samsung", "galaxy", "mobile", "phone", "launch", "price", "offer", "discount", "whatsapp", "vivo", "motorola",
                    "ai", "chatgpt", "update", "android", "iphone", "google", "feature", "model", "oneplus", "xiaomi", "realme"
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
            print(f"⚠️ {site['name']} ಪರಿಶೀಲಿಸುವಾಗ ತೊಂದರೆ: SSL/Network Bypass Issue")
            sys.stdout.flush()

        time.sleep(3)

print("🚀 ಮಲ್ಟಿ-ನಿಚ್ ಬ್ಲಾಗ್ ಅಲರ್ಟ್ ಬಾಟ್ ಲೈವ್ ಆಗಿದೆ!")
sys.stdout.flush()

while True:
    check_all_official_websites()
    print("\n⌛ ಸಂಪೂರ್ಣ ಸುತ್ತು ಮುಗಿದಿದೆ. ಮುಂದಿನ ಪರಿಶೀಲನೆ 15 ನಿಮಿಷಗಳ ನಂತರ ನಡೆಯಲಿದೆ...\n")
    sys.stdout.flush()
    time.sleep(900)
