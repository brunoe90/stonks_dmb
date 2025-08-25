import yfinance as yf
import json

url_token = "token"
url_cot_opciones = {
    "GGAL": "/api/v2/BCBA/Titulos/GGAL/Opciones",
    "PAMP": "/api/v2/BCBA/Titulos/PAMP/Opciones",
}


# Clase para menejo de API iol
class YF:
    def get_current_price(self,ticker):
        try:
            stock = yf.Ticker(ticker)
            info = stock.info
            currentPrice = stock.info['currentPrice']
            # return currentPrice
        except Exception as e:
            print(f"Error: {e}")
            return None
        return currentPrice