import requests
from bs4 import BeautifulSoup
from telegram import Bot

# === CONFIG ===
TOKEN = "8257676587:AAEtel2N1vmJc_VShcUUpOSiOBJfGFOkqGc"   # Replace with your BotFather token
CHANNEL = "@pib_upsc_updates"   # Replace with your channel username

URL = "https://www.pib.gov.in/indexd.aspx"

def get_articles():
    response = requests.get(URL)
    soup = BeautifulSoup(response.text, "html.parser")

    # Find PIB press release links
    articles = soup.select('a[href*="PressReleseDetail.aspx"]')

    new_articles = []
    for a in articles:
        title = a.get_text(strip=True)
        link = "https://www.pib.gov.in" + a["href"]
        new_articles.append({"title": title, "link": link})

    return new_articles

def post_articles(bot, articles):
    if not articles:
        print("ℹ️ No new articles found.")
        return

    for art in articles:
        msg = f"📰 {art['title']}\n🔗 {art['link']}"
        bot.send_message(chat_id=CHANNEL, text=msg)
        print(f"✅ Posted: {art['title']}")

if __name__ == "__main__":
    bot = Bot(token=TOKEN)
    articles = get_articles()
    post_articles(bot, articles)
