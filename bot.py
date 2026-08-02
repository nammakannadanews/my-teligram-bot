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

# ಸಂಪೂರ್ಣ ಆಫೀಶಿಯಲ್ ವೆಬ್‌ಸೈಟ್‌ಗಳ ಲಿಸ್ಟ್ (Govt Jobs + Schemes + Education + Tech)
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
        "name": "KSRTC (ಕರ್ನಾಟಕ ರಸ್ತೆ ಸಾರಿಗೆ ನಿಗಮ)",
        "url": "https://ksrtc.karnataka.gov.in/",
        "base_url": "https://ksrtc.karnataka.gov.in"
    },
    {
        "name": "High Court of Karnataka Recruitment",
        "url": "https://karnatakajudiciary.kar.nic.in/recruitment.php",
        "base_url": "https://karnatakajudiciary.kar.nic.in"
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
    {
        "name": "UPSC (ಕೇಂದ್ರ ನಾಗರಿಕ ಸೇವೆಗಳು)",
        "url": "https://upsc.gov.in/examinations/notifications",
        "base_url": "https://upsc.gov.in"
    },
    {
        "name": "RRB (ರೈಲ್ವೆ ನೇಮಕಾತಿ ಮಂಡಳಿ - ಬೆಂಗಳೂರು)",
        "url": "https://www.rrbbnc.gov.in/",
        "base_url": "https://www.rrbbnc.gov.in"
    },
    {
        "name": "National Career Service (NCS Govt Job Portal)",
        "url": "https://www.ncs.gov.in/",
        "base_url": "https://www.ncs.gov.in"
    },

    # --- 2. ಖಾಸಗಿ ಉದ್ಯೋಗಗಳ ಆಫೀಶಿಯಲ್ ಸೈಟ್‌ಗಳು (Private Jobs) ---
    {
        "name": "LinkedIn Jobs India",
        "url": "https://in.linkedin.com/jobs/search?keywords=karnataka%20jobs",
        "base_url": "https://in.linkedin.com"
    },
    {
        "name": "TimesJobs (ಖಾಸಗಿ ಕಂಪನಿ ನೇಮಕಾತಿ)",
        "url": "https://www.timesjobs.com/candidate/job-search.html?from=submit&txtKeywords=bangalore",
        "base_url": "https://www.timesjobs.com"
    },
    {
        "name": "Naukri Official Walk-ins",
        "url": "https://www.naukri.com/walkin-jobs-in-bangalore",
        "base_url": "https://www.naukri.com"
    },

    # --- 3. ಯೋಜನೆಗಳು, ರೇಷನ್ ಕಾರ್ಡ್, ಸ್ಕಾಲರ್‌ಶಿಪ್ & ಪರೀಕ್ಷಾ ಮಂಡಳಿ ಸೈಟ್‌ಗಳು ---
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
        "name": "Food & Civil Supplies (ಆಹಾರ ಇಲಾಖೆ / ರೇಷನ್ ಕಾರ್ಡ್)",
        "url": "https://ahs.karnataka.gov.in/",
        "base_url": "https://ahs.karnataka.gov.in"
    },
    {
        "name": "Kutumba Portal Karnataka (ಕುಟುಂಬ ಪೋರ್ಟಲ್)",
        "url": "https://kutumba.karnataka.gov.in/",
        "base_url": "https://kutumba.karnataka.gov.in"
    },
    {
        "name": "SSP Scholarship Portal (ರಾಜ್ಯ ವಿದ್ಯಾರ್ಥಿವೇತನ)",
        "url": "https://ssp.postmatric.karnataka.gov.in/",
        "base_url": "https://ssp.postmatric.karnataka.gov.in"
    },
    {
        "name": "National Scholarship Portal (NSP - ಕೇಂದ್ರ ವಿದ್ಯಾರ್ಥಿವೇತನ)",
        "url": "https://scholarships.gov.in/",
        "base_url": "https://scholarships.gov.in"
    },
    {
        "name": "PM Kisan Samman Nidhi (ರೈತರ ಯೋಜನೆ)",
        "url": "https://pmkisan.gov.in/",
        "base_url": "https://pmkisan.gov.in"
    },
    {
        "name": "KSEAB (SSLC & PUC ಪರೀಕ್ಷಾ ಮಂಡಳಿ)",
        "url": "https://kseab.karnataka.gov.in/",
        "base_url": "https://kseab.karnataka.gov.in"
    },
    {
        "name": "VTU Official (ವಿಶ್ಲೇಶ್ವರಯ್ಯ ತಾಂತ್ರಿಕ ವಿಶ್ವವಿದ್ಯಾಲಯ)",
        "url": "https://vtu.ac.in/",
        "base_url": "https://vtu.ac.in"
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

    # --- 4. ಮಾಧ್ಯಮ & ನ್ಯೂಸ್ ಆಫೀಶಿಯಲ್ ---
    {
        "name": "ವಿಜಯ ಕರ್ನಾಟಕ (Vijay Karnataka Jobs & News)",
        "url": "https://vijaykarnataka.com/career/job-news/articlelist/18021115.cms",
        "base_url": "https://vijaykarnataka.com"
    },

    # --- 5. ಪ್ರಮುಖ ಆಫೀಶಿಯಲ್ ಟೆಕ್ & ಮೊಬೈಲ್ ಬ್ರಾಂಡ್ ಸೈಟ್‌ಗಳು ---
    {
        "name": "WhatsApp Official Blog",
        "url": "https://blog.whatsapp.com/",
        "base_url": "https://blog.whatsapp.com"
    },
    {
        "name": "Samsung Newsroom India",
        "url": "https://news.samsung.com/in/",
        "base_url": "https://news.samsung.com"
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
        "name": "Realme Newsroom",
        "url": "https://www.realme.com/in/newsroom",
        "base_url": "https://www.realme.com"
    },
    {
        "name": "Vivo India Newsroom",
        "url": "https://www.vivo.com/in/about-vivo/news",
        "base_url": "https://www.vivo.com"
    },
    {
        "name": "Motorola India",
        "url": "https://www.motorola.in/",
        "base_url": "https://www.motorola.in"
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
    print("\n🔍 ಎಲ್ಲಾ ಆಫೀಶಿಯಲ್ ಸರ್ಕಾರಿ/ಖಾಸಗಿ ಉದ್ಯೋಗಗಳು, ಯೋಜನೆಗಳು, ರೇಷನ್ ಕಾರ್ಡ್, ಸ್ಕಾಲರ್‌ಶಿಪ್, VTU ಮತ್ತು ಟೆಕ್ ವೆಬ್‌ಸೈಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತಿದೆ...")
    sys.stdout.flush()
    
    # KPSC, India Post, KSRTC ನಂತಹ ಸೈಟ್‌ಗಳು ಬ್ಲಾಕ್ ಮಾಡದಿರಲು ಪೂರ್ಣ Chrome Browser Headers
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9,kn;q=0.8',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Ch-Ua': '"Not/A)Brand";v="8", "Chromium";v="126", "Google Chrome";v="126"'
    })

    for site in OFFICIAL_WEBSITES:
        try:
            print(f"🔄 ಪರಿಶೀಲಿಸಲಾಗುತ್ತಿದೆ: {site['name']}...")
            sys.stdout.flush()

            # KPSC/KSRTC ಗಾಗಿ allow_redirects=True ಮತ್ತು timeout=60 ಸೆಕೆಂಡ್ (1 ನಿಮಿಷ)
            response = session.get(site["url"], timeout=60, verify=False, allow_redirects=True)
            
            if response.status_code not in [200, 301, 302]:
                print(f"⚠️ {site['name']} - Server response status: {response.status_code}")
                sys.stdout.flush()
                time.sleep(10)
                continue

            soup = BeautifulSoup(response.text, 'html.parser')

            found_count = 0
            for link in soup.find_all('a', href=True):
                text = link.text.strip()
                href = link['href']

                keywords = [
                    # Govt & Private Jobs Keywords
                    "recruitment", "notification", "ನೇಮಕಾತಿ", "gds", "ksp", "ksrtc", "kpsc", "apply", "2026", "option entry", "post", "upsc", "rrb", "job", "judiciary",
                    "fresher", "walkin", "interview", "software", "engineer", "hiring", "tcs", "infosys", "wipro", "work from home",
                    # Govt Schemes, Ration Card, Scholarship & Results Keywords
                    "scheme", "yojana", "ಯೋಜನೆ", "ಅರ್ಜಿ", "ಸೌಲಭ್ಯ", "scholarship", "subsidy", "bhasini", "ssp", "nsp", "pmkisan", "ration", "ಪಡಿತರ", "kutumba", "sslc", "puc", "vtu", "result",
                    # Mobile & Tech Keywords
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
                            f"🚨 **ಆಫೀಶಿಯಲ್ ಅಪ್‌ಡೇಟ್ ಬಂದಿದೆ!**\n\n"
                            f"📌 **ಮೂಲ [{site['name']}]:** {text}\n\n"
                            f"🔗 **ಲಿಂಕ್:** {full_link}\n\n"
                            f"⚡ *ತಕ್ಷಣ ನಿನ್ನ ಬ್ಲಾಗ್‌ನಲ್ಲಿ ಪಬ್ಲಿಷ್ ಮಾಡು!*"
                        )
                        print(f"🟩 ಹೊಸ ಆಫೀಶಿಯಲ್ ಅಪ್‌ಡೇಟ್ ಸಿಕ್ಕಿದೆ [{site['name']}]: {text[:35]}...")
                        sys.stdout.flush()
                        send_telegram_message(msg)

            if found_count == 0:
                print(f"🟩 {site['name']} ಪರಿಶೀಲನೆ ಪೂರ್ಣಗೊಂಡಿದೆ.")
                sys.stdout.flush()

        except Exception as e:
            print(f"⚠️ {site['name']} ಪರಿಶೀಲಿಸುವಾಗ ತಾಂತ್ರಿಕ ತೊಂದರೆ (ಮುಂದಿನ ಸುತ್ತಿನಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗುವುದು)")
            sys.stdout.flush()

        # ಸೈಟ್‌ಗಳ ನಡುವೆ 10 ಸೆಕೆಂಡ್ ಗ್ಯಾಪ್ (ಸ್ಮೂತ್ ಹಾಗೂ ಫಾಸ್ಟ್ ರನ್ನಿಂಗ್‌ಗೆ)
        time.sleep(10)

print("🚀 ಮಲ್ಟಿ-ನಿಚ್ (ಉದ್ಯೋಗ, ಯೋಜನೆಗಳು, ರೇಷನ್ ಕಾರ್ಡ್, ಸ್ಕಾಲರ್‌ಶಿಪ್, VTU & ಟೆಕ್) ಬ್ಲಾಗ್ ಅಲರ್ಟ್ ಬಾಟ್ ಲೈವ್ ಆಗಿದೆ!")
sys.stdout.flush()

# ಲೂಪ್ ರನ್ ಮಾಡುವುದು
while True:
    check_all_official_websites()
    print("\n⌛ ಸಂಪೂರ್ಣ ಸುತ್ತು ಮುಗಿದಿದೆ. ಮುಂದಿನ ಪರಿಶೀಲನೆ 15 ನಿಮಿಷಗಳ ನಂತರ ನಡೆಯಲಿದೆ...\n")
    sys.stdout.flush()
    time.sleep(900)
