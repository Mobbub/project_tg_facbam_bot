from telegram_bot.api.endpoints.utils.mathUtils import round_half_up

def calculate_average_stats(matches):

    total_matches = len(matches)

    avg_kills = round_half_up(
        sum(m["kills"] for m in matches) / total_matches
    )

    avg_deaths = round_half_up(
        sum(m["deaths"] for m in matches) / total_matches
    )

    avg_assists = round_half_up(
        sum(m["assists"] for m in matches) / total_matches
    )

    avg_kd = round(
        sum(m["kd"] for m in matches) / total_matches,
        2
    )

    avg_kr = round(
        sum(m["kr"] for m in matches) / total_matches,
        2
    )

    avg_adr = round(
        sum(m["adr"] for m in matches) / total_matches,
        2
    )

    avg_hs = round_half_up(
        sum(m["hs"] for m in matches) / total_matches
    )

    return (
        avg_kills,
        avg_deaths,
        avg_assists,
        avg_kd,
        avg_kr,
        avg_adr,
        avg_hs
    )