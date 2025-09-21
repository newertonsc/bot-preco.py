import requests
from bs4 import BeautifulSoup
import time
import os
import telegram

URL = os.getenv("URL_PRODUTO")
PRECO_DESEJADO = float(os.getenv("PRECO_DESEJADO"))
TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

bot = telegram.Bot(token=TOKEN)

def verificar_preco():
    headers = {"User-Agent": "Mozilla/5.0"}
    page = requests.get(URL, headers=headers)
    soup = BeautifulSoup(page.content, "html.parser")
    preco_str = soup.find("span", {"class": "a-price-whole"}).get_text().replace(".", "")
    preco = float(preco_str.replace(",", "."))
    
    if preco <= PRECO_DESEJADO:
        mensagem = f"🔥 O produto está por R${preco}! Veja aqui: {URL}"
        bot.send_message(chat_id=CHAT_ID, text=mensagem)

while True:
    try:
        verificar_preco()
    except Exception as e:
        bot.send_message(chat_id=CHAT_ID, text=f"⚠️ Erro no bot: {e}")
    time.sleep(3600)
