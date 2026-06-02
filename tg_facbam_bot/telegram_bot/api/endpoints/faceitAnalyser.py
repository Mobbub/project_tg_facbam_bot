import requests
import os
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv(usecwd=True))

API_KEY_FACEITANALYSER = os.getenv("API_KEY_FACEITANALYSER")
BASE_URL = "https://faceitanalyser.com/api"


def req_elo_max(player_id):
    url = f"{BASE_URL}/stats/{player_id}?key={API_KEY_FACEITANALYSER}"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        data = response.json()

        # Максимальное ELO
        highest_elo = data.get("highest_elo")

        if highest_elo is None:
            print("Не удалось получить highest_elo")
            return None

        return int(highest_elo)

    except requests.exceptions.RequestException as e:
        print(f"Ошибка запроса: {e}")
        return None
    except Exception as e:
        print(f"Ошибка: {e}")
        return None