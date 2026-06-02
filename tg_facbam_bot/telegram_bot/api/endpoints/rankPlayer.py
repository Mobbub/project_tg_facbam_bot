import random


RANK_RULES = [
    {
        "avg": lambda x: x <= 13,
        "kd": lambda x: True,
        "adr": lambda x: True,
        "titles": [
            "ПУГАЧ",
            "ТРОЛЛЬ",
            "СКУФ",
            "ПИВАС",
            "АБРЭК",
            "ЗИБЕРТ1715 В ПРАЙМЕ",
            "РЕЗИНОВЫЕ ПУЛИ"
        ]
    },

    {
        "avg": lambda x: x == 14,
        "kd": lambda x: x == 0.88,
        "adr": lambda x: True,
        "titles": ["JOKER1488"]
    },

    {
        "avg": lambda x: x == 14,
        "kd": lambda x: 0.89 <= x <= 0.99,
        "adr": lambda x: 60 <= x <= 80,
        "titles": [
            "РОЖДЕН КАЧАТЬ ШИНЫ",
            "ВЕЧНАЯ ОПОРА",
            "ЧТО СВОБОДНО?",
            "СТОРОЖ"
        ]
    },

    {
        "avg": lambda x: x == 14,
        "kd": lambda x: x >= 1,
        "adr": lambda x: x >= 80,
        "titles": [
            "ВЯЛЫЧ",
            "СКОРОСТРЕЛ",
            "НЕДО-ИГРОК",
            "МОЖЕШЬ НО НЕ ХОЧЕШЬ",
            "НЕМОЩЬ"
        ]
    },

    {
        "avg": lambda x: 15 <= x <= 17,
        "kd": lambda x: 0.8 <= x <= 0.99,
        "adr": lambda x: 70 <= x <= 83,
        "titles": [
            "ГОЛОВАСТИК",
            "СОСУНОК"
        ]
    },

    {
        "avg": lambda x: 15 <= x <= 17,
        "kd": lambda x: 1.0 <= x <= 1.09,
        "adr": lambda x: 76 <= x <= 85,
        "titles": [
            "ИДУЩИЙ ЗА СТАДОМ",
            "НПС",
            "БОЛВАН",
            "ТУМБА-ЮМБА",
            "ВРОДЕ НОРМ",
            "НЕЧЕМ ГОРДИТЬСЯ"
        ]
    },

    {
        "avg": lambda x: 15 <= x <= 17,
        "kd": lambda x: 1.10 <= x <= 1.19,
        "adr": lambda x: 70 <= x <= 90,
        "titles": [
            "НОРМ",
            "НАДЕЖДА СВОЕГО ЛОББИ"
        ]
    },

    {
        "avg": lambda x: 15 <= x <= 18,
        "kd": lambda x: 1.20 <= x <= 1.40,
        "adr": lambda x: 70 <= x <= 85,
        "titles": [
            "ПРОДАВЕЦ",
            "ЦЫГАН",
            "ОБРЫГАН",
            "ЭГОИСТ"
        ]
    },

    {
        "avg": lambda x: x == 18,
        "kd": lambda x: 0.8 <= x <= 0.99,
        "adr": lambda x: 70 <= x <= 83,
        "titles": [
            "МЯСО НА РАЗМЕН",
            "ПОСМОТРЕЛ ДЕМКУ ДОНКА И ТАКОЙ ТИПО ВАААУ ХОЧУ ТАК ЖЕ"
        ]
    },

    {
        "avg": lambda x: x == 18,
        "kd": lambda x: 1.0 <= x <= 1.14,
        "adr": lambda x: 84 <= x <= 89,
        "titles": [
            "ТЮФЯК",
            "НЕДОКЕРРИ"
        ]
    },

    {
        "avg": lambda x: x == 18,
        "kd": lambda x: x >= 1.15,
        "adr": lambda x: x >= 90,
        "titles": [
            "НАДЕЖДА СВОЕГО ЛОББИ",
            "ЛУЧШЕ БОЛЬШИНСТВА"
        ]
    },

    {
        "avg": lambda x: 19 <= x <= 20,
        "kd": lambda x: True,
        "adr": lambda x: x < 100,
        "titles": [
            "ПРОСТОЙ ШАРОЕБ",
            "ПЕРТЫЙ ДЕГЕНЕРАТ",
            "ЧЕРВЯК",
            "ПОДСОС СИСТЕМЫ",
            "СОСАЛКА ГАБЕНА",
            "ЖЕРТВА ВИНСТРИКА",
            "ИМЕНИННИК",
            "СОЛНЕЧНЫЙ РЕБЕНОК",
            "ЖЕРТВА ПОДКРУТКИ"
        ]
    },

    {
        "avg": lambda x: 19 <= x <= 30,
        "kd": lambda x: True,
        "adr": lambda x: x >= 100,
        "titles": [
            "ЭЛИТНЫЙ ШАРОЕБ",
            "РОБОКОП",
            "КРЕЩЕННЫЙ ДВАЖДЫ",
            "ОСЕЛ",
            "ВЫХОДЕЦ AIM LABS'А",
            "ЗАСЛУЖЕННЫЙ КАНДИДАТ ШАРЫ"
        ]
    },
]


DEFAULT_TITLES = [
    "УНИКУМ",
    "ЗАГАДКА ЛОББИ",
    "НЕФОРМАТ",
    "ВНЕ КАТЕГОРИЙ",
    "НЕПОНЯТНЫЙ ПРЕДМЕТ"
]


# Создаём словарь: звание -> индекс правила (для быстрого поиска)
RANK_TO_CATEGORY = {}
for idx, rule in enumerate(RANK_RULES):
    for title in rule["titles"]:
        RANK_TO_CATEGORY[title] = idx
for title in DEFAULT_TITLES:
    RANK_TO_CATEGORY[title] = None  # Default категория


def get_category_key(avg: int, kd: float, adr: float):
    for idx, rule in enumerate(RANK_RULES):
        if (
            rule["avg"](avg)
            and rule["kd"](kd)
            and rule["adr"](adr)
        ):
            return idx
    return None


def get_rank(avg: int, kd: float, adr: float, old_rank):    
    # Определяем новую категорию по статистике
    new_category = get_category_key(avg, kd, adr)
    
    # Если у игрока ещё не было звания - выдаём новое
    if old_rank is None:
        if new_category is not None:
            return random.choice(RANK_RULES[new_category]["titles"]), True
        else:
            return random.choice(DEFAULT_TITLES), True
    
    # Определяем старую категорию по старому званию
    old_category = RANK_TO_CATEGORY.get(old_rank)
    
    # Если старая категория не найдена (такого быть не должно, но на всякий случай)
    if old_category is None:
        if new_category is not None:
            return random.choice(RANK_RULES[new_category]["titles"]), True
        else:
            return random.choice(DEFAULT_TITLES), True
    
    # Если категория НЕ изменилась - возвращаем старое звание
    if new_category == old_category:
        return old_rank, False
    
    # Категория изменилась - выдаём новое рандомное звание
    if new_category is not None:
        return random.choice(RANK_RULES[new_category]["titles"]), True
    else:
        return random.choice(DEFAULT_TITLES), True