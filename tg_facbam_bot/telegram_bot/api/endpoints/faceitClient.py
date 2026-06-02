import requests, os, tls_client
from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv(usecwd=True))

API_KEY_FACEIT = os.getenv('API_KEY_FACEIT')
URL_BASE_FACEIT = os.getenv('URL_BASE_FACEIT')

def req_last_matches(player_id, target_matches=30):

    HEADERS = {
        "Authorization": f"Bearer {API_KEY_FACEIT}"
    }

    matches_data = []
    offset = 0


    while len(matches_data) < target_matches:
        try:
            history_response = requests.get(
                f"{URL_BASE_FACEIT}/players/{player_id}/history"
                f"?game=cs2&offset={offset}&limit=20",
                headers=HEADERS
            )

            if history_response.status_code != 200:
                break

            history = history_response.json().get("items", [])


            if not history:
                break

            for match in history:

                if len(matches_data) >= target_matches:
                    break

                match_id = match["match_id"]

                try:
                    stats_response = requests.get(
                        f"{URL_BASE_FACEIT}/matches/{match_id}/stats",
                        headers=HEADERS
                    )

                    if stats_response.status_code != 200:
                        continue

                    stats_data = stats_response.json()

                    found = False

                    for rnd in stats_data.get("rounds", []):

                        for team in rnd.get("teams", []):

                            for player in team.get("players", []):

                                # Поиск игрока по player_id
                                if player.get("player_id") == player_id:
                                    s = player.get(
                                        "player_stats", {}
                                    )

                                    kills = int(
                                        s.get("Kills", 0)
                                    )
                                    deaths = int(
                                        s.get("Deaths", 0)
                                    )
                                    assists = int(
                                        s.get("Assists", 0)
                                    )

                                    rounds = int(
                                        rnd.get(
                                            "round_stats", {}
                                        ).get("Rounds", 1)
                                    )

                                    kd = round(
                                        kills / max(deaths, 1),
                                        2
                                    )

                                    kr = round(
                                        kills / max(rounds, 1),
                                        2
                                    )

                                    adr = (
                                        s.get("ADR")
                                        or s.get(
                                            "Average Damage per Round"
                                        )
                                        or s.get(
                                            "Damage per Round"
                                        )
                                        or 0
                                    )

                                    try:
                                        adr = float(adr)
                                    except:
                                        adr = 0

                                    hs = (
                                        s.get("Headshots %")
                                        or s.get("Headshots")
                                        or s.get("HS%")
                                        or 0
                                    )

                                    if isinstance(hs, str):
                                        hs = hs.replace("%", "")

                                    try:
                                        hs = float(hs)
                                    except:
                                        hs = 0

                                    matches_data.append({
                                        "kills": kills,
                                        "deaths": deaths,
                                        "assists": assists,
                                        "kd": kd,
                                        "kr": kr,
                                        "adr": adr,
                                        "hs": hs,
                                    })

                                    last_match_id = match_id
                                    found = True
                                    break

                            if found:
                                break

                        if found:
                            break

                except Exception as e:
                    continue

            offset += 20

        except Exception as e:
            break

    return matches_data

def req_player_id(nickname):
    url = f"{URL_BASE_FACEIT}/players"

    headers = {
        "Authorization": f"Bearer {API_KEY_FACEIT}"
    }

    params = {
        "nickname": nickname
    }

    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=10
    )

    if response.status_code == 404:
        return None

    response.raise_for_status()

    data = response.json()

    return data.get("player_id")


def req_actual_nickname(player_id):
    url = f"{URL_BASE_FACEIT}/players/{player_id}"

    headers = {
        "Authorization": f"Bearer {API_KEY_FACEIT}"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=10
    )

    if response.status_code == 404:
        return None

    response.raise_for_status()

    data = response.json()

    return data.get("nickname")


def req_elo(member):
    elo = 0

    url = f"https://www.faceit.com/api/users/v1/nicknames/{member}"

    session = tls_client.Session(
        client_identifier="chrome_120",
        random_tls_extension_order=True
    )

    headers = {
        "accept": "application/json, text/plain, */*",
        "accept-language": "en-US,en;q=0.9",
        "referer": "https://www.faceit.com/",
        "user-agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 Chrome/120 Safari/537.36"
        )
    }

    response = session.get(url, headers=headers)

    response_json = response.json()

    elo = response_json["payload"]["games"]["cs2"]["faceit_elo"]

    return elo

def is_image_url_simple(url):
    image_extensions = ('.jpg', '.jpeg', '.png', '.ico')
    return url.lower().endswith(image_extensions)


def req_faceit_avatar(nickname):
    headers = {
        "Authorization": f"Bearer {API_KEY_FACEIT}"
    }

    params = {
        "nickname": nickname
    }

    response = requests.get(
        "https://open.faceit.com/data/v4/players",
        headers=headers,
        params=params,
        timeout=10
    )

    if response.status_code != 200:
        return None

    data = response.json()

    avatar_url = data.get("avatar")

    if is_image_url_simple(avatar_url):
        return avatar_url
    return None

def req_last_match(player_id):
    headers = {
        "Authorization": f"Bearer {API_KEY_FACEIT}"
    }

    try:
        url = f"{URL_BASE_FACEIT}/players/{player_id}/history"

        params = {
            "game": "cs2",
            "limit": 1,
            "offset": 0
        }

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        items = data.get("items", [])

        if not items:
            return None

        last_match = items[0]
        match_id = last_match.get("match_id")

        return match_id

    except requests.exceptions.RequestException as e:
        return None

    except Exception as e:
        return None

def req_total_matches(player_id):
    headers = {
        "Authorization": f"Bearer {API_KEY_FACEIT}"
    }

    try:
        print("[1] Отправляем запрос статистики игрока...")

        response = requests.get(
            f"{URL_BASE_FACEIT}/players/{player_id}/stats/cs2",
            headers=headers,
            timeout=15
        )

        print(f"[2] Status code: {response.status_code}")

        response.raise_for_status()

        data = response.json()

        lifetime = data.get("lifetime", {})

        matches = lifetime.get("Matches")

        if matches is None:
            print("[4] Поле Matches не найдено")
            return 0

        total_matches = int(matches)

        return total_matches

    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Ошибка запроса: {e}")
        return None

    except (ValueError, TypeError) as e:
        print(f"[ERROR] Ошибка обработки данных: {e}")
        return None
    