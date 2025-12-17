import requests
import logging

logging.basicConfig(level=logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def get_exchange_rate():
    try:
        logger.info("Запрос курса валют...")
        response = requests.get('https://api.exchangerate-api.com/v4/latest/USD')
        response.raise_for_status()
        
        data = response.json()
        usd_to_rub = data['rates']['RUB']
        
        logger.info(f"Текущий курс USD/RUB: {usd_to_rub}")
        return usd_to_rub
        
    except requests.exceptions.RequestException as e:
        logger.error(f"Ошибка при запросе: {e}")
        return None

if __name__ == "__main__":
    rate = get_exchange_rate()
    if rate:
        print(f"Курс USD к RUB: {rate}")