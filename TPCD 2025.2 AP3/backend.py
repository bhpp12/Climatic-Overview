import requests
import pandas as pd

class WeatherService:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url_geo = "http://api.openweathermap.org/geo/1.0/direct"
        self.base_url_weather = "https://api.openweathermap.org/data/2.5/weather"
        self.base_url_forecast = "https://api.openweathermap.org/data/2.5/forecast"

    def buscar_coordenadas(self, cidade_nome):
        """Busca a latitude e longitude da cidade (Geocoding API)"""
        try:
            params = {"q": cidade_nome, "limit": 1, "appid": self.api_key}
            response = requests.get(self.base_url_geo, params=params)
            dados = response.json()
            if dados:
                return dados[0]["lat"], dados[0]["lon"]
            return None, None
        except Exception as e:
            print(f"Erro ao buscar coordenadas: {e}")
            return None, None

    def buscar_clima_atual(self, lat, lon):
        """Busca o clima atual usando as coordenadas"""
        try:
            params = {
                "lat": lat, "lon": lon, "appid": self.api_key, 
                "units": "metric", "lang": "pt_br"
            }
            response = requests.get(self.base_url_weather, params=params)
            return response.json()
        except Exception as e:
            return None

    def buscar_previsao_5_dias(self, lat, lon):
        """
        Busca a previsão para 5 dias.
        """
        try:
            params = {"lat": lat, "lon": lon, "appid": self.api_key, "units": "metric"}
            response = requests.get(self.base_url_forecast, params=params)
            dados = response.json()
            
            traducoes = {
                "Clear": "Céu Limpo", 
                "Clouds": "Nublado", 
                "Rain": "Chuva",
                "Drizzle": "Garoa", 
                "Thunderstorm": "Tempestade", 
                "Snow": "Neve", 
                "Mist": "Névoa"
            }

            lista_previsao = [
                {
                    "Data/Hora": item['dt_txt'],
                    "Temperatura (°C)": item['main']['temp'],
                    "Sensação Térmica (°C)": item['main']['feels_like'],
                    "Umidade (%)": item['main']['humidity'],
                    "Clima": traducoes.get(item['weather'][0]['main'], item['weather'][0]['main'])
                }
                for item in dados['list']
            ]
            
            return pd.DataFrame(lista_previsao)
        except Exception as e:
            print(f"Erro no processamento da previsão: {e}")
            return pd.DataFrame()

    def buscar_poluicao(self, lat, lon):
        """Busca dados de poluição do ar (Air Pollution API)"""
        try:
            url = "http://api.openweathermap.org/data/2.5/air_pollution"
            params = {"lat": lat, "lon": lon, "appid": self.api_key}
            response = requests.get(url, params=params)
            dados = response.json()
            return dados['list'][0]['main']['aqi'] if dados else None
        except Exception as e:
            return None