import requests
from dotenv import load_dotenv
import os

load_dotenv()

KEY = os.getenv("CURRENCY_KEY")

def  buscar_cotacao():
    url=f"https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL?token={KEY}"
    resposta=requests.get(url)
    infos=resposta.json()
    cotas = {
        "dolar": round(float(infos["USDBRL"]["low"]), 2),
        "euro": round(float(infos["EURBRL"]["low"]), 2),
    }
    return cotas