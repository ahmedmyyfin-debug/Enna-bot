import requests
from bs4 import BeautifulSoup
import time, hashlib

TOKEN = "8742432004 :AAEkwniGvwwvpRfwv6X3
nlwZK3ybHibj20g"
CHAT_ID = "1271868564"
URL = "https://www.enna.dz"

def get_hash():
    try:
        r = requests.get(URL, timeout=15)
        return hashlib.md5(r.text.encode()).hexdigest()
    except:
        return None

def send(msg):
    requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage",
                  data={"chat_id": CHAT_ID, "text": msg})

send("✅ البوت شغّال!")
last = get_hash()
while True:
    time.sleep(300)
    new = get_hash()
    if new and new != last:
        send("🚨 تغيير في enna.dz!\nhttps://www.enna.dz")
        last = new
