import requests
from dotenv import load_dotenv
import os

load_dotenv()

KEY = os.getenv("WEATHER_KEY")

def buscar_clima(cidade):
    url=f"http://api.weatherapi.com/v1/forecast.json?key={KEY}&q={cidade}&days=3&lang=pt"
    resposta=requests.get(url)
    if resposta.status_code != 200:
        return None
    infos=resposta.json()
    partes = infos["forecast"]["forecastday"][0]["date"].split("-")
    data = f"{partes[2]}/{partes[1]}/{partes[0]}"
    dados = {
        "nome": infos["location"]["name"],
        "pais": infos["location"]["country"],
        "temperatura": infos["current"]["temp_c"],
        "condicao": infos["current"]["condition"]["text"],
        "chance_chuva": infos["forecast"]["forecastday"][0]["day"]["daily_chance_of_rain"],
        "umidade": infos["current"]["humidity"],
        "data": data,
        "maxima": infos["forecast"]["forecastday"][0]["day"]["maxtemp_c"],
        "minima": infos["forecast"]["forecastday"][0]["day"]["mintemp_c"],
        "vento": infos["forecast"]["forecastday"][0]["day"]["maxwind_kph"]
    }
    return dados