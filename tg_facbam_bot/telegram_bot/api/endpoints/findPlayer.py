import logging.config
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup

import re
from urllib.parse import urlparse

from telegram_bot.api.endpoints.faceitClient import req_player_id, req_actual_nickname, req_elo, req_last_matches, req_faceit_avatar, req_last_match, req_total_matches
from telegram_bot.api.endpoints.stats import calculate_average_stats
from telegram_bot.api.endpoints.faceitAnalyser import req_elo_max
from telegram_bot.api.endpoints.rankPlayer import get_rank

from telegram_bot.db.crud import get_user_info, update_user, validate_user, check_player_exists, update_player, check_last_match, get_player_info, log_event

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)

def create_menu_markup():
    menu_markup = InlineKeyboardMarkup(row_width=1)

    menu_markup.add(
            InlineKeyboardButton("Комментарии", callback_data="comments"),
            InlineKeyboardButton("Оценить", callback_data="evaluate")
    )
    return menu_markup

menu_markup = create_menu_markup()

def input_check(message):
    if not message or not isinstance(message, str):
        return False
    
    message = message.strip()
    
    url_pattern = re.compile(
        r'^(?:http[s]?://)?'
        r'(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+'
        r'[a-zA-Z]{2,}'
        r'(?::\d+)?'
        r'(?:/[^\s]*)?$',
        re.IGNORECASE
    )
    
    try:
        parsed = urlparse(message)
        
        if parsed.scheme and parsed.netloc:
            return True
        elif parsed.netloc:
            return True
        
        if '.' in message and not message.startswith('.') and ' ' not in message:
            if url_pattern.match(message):
                return True
            else:
                return False
    except:
        pass
    
    if url_pattern.match(message):
        return True
    
    simple_domain = re.compile(r'^[a-zA-Z0-9][a-zA-Z0-9-]{0,61}[a-zA-Z0-9]?\.[a-zA-Z]{2,}$')
    if simple_domain.match(message):
        return True
    
    return False

def extracting_nickname(url):
    parsed = urlparse(url)

    match = re.search(r'/players/([^/?]+)', parsed.path)
    if match:
        return match.group(1)
    return None

def register_handlers(bot):
    @bot.message_handler(func=lambda message: message.text == "Найти игрока")
    def find_player(message):
        logger.info(f"Received message: {message.text} from chat {message.chat.id} ({message.from_user.username})")
        
        chat_id = message.chat.id

        if not validate_user(chat_id):
            update_user(message.chat.id)
            logger.error(f"Missing data for chat_id: {chat_id}")

        user = get_user_info(chat_id)

        msg = bot.send_message(
            user.chat_id, 
            'Введи ссылку на faceit профиль игрока/Введи никнейм игрока'
        )

        bot.register_next_step_handler(
            msg, 
            find_player_result
        )
    
    def find_player_result(message):
        logger.info(f"Received message: {message.text} from chat {message.chat.id} ({message.from_user.username})")
        
        log_event(
            chat_id=message.chat.id,
            username=message.from_user.username,
            event_type="message",
            event_name="Найти игрока"
        )
        
        if input_check(message.text):
            nickname = extracting_nickname(message.text)
        else:
            nickname = message.text
        
        player_id = req_player_id(nickname)
        
        if player_id is None:
            bot.send_message(
                message.chat.id,
                f'❌ Игрок с ником/ссылки "{nickname}" не найден.\n\n'
                f'Пожалуйста, научитесь пользоваться клавиаутрой и мышкой'
            )
            return
        
        update_user(message.chat.id, player_id=player_id)
        
        user = get_user_info(message.chat.id)
        
        nickname_actual = req_actual_nickname(user.player_id)
        
        if nickname_actual is None:
            bot.send_message(
                user.chat_id,
                f'❌ Не удалось получить данные об игроке. Возможно, профиль скрыт или удален. Харэ миссать по клавишам'
            )
            return
        
        last_match = req_last_match(player_id)

        if last_match is None:
            bot.send_message(
                user.chat_id,
                f'❌ Ты какого то абрыгана скинул, он не играет.'
            )
            return
        
        if check_player_exists(user.player_id) and check_last_match(user.player_id, last_match):
            player = get_player_info(user.player_id)
            
            avg_kills = player.avg_kills
            avg_deaths = player.avg_deaths
            avg_assists = player.avg_assists
            kd = player.kd
            kr = player.kr
            adr = player.adr
            hs = player.hs
            elo = player.elo
            avatar = player.avatar
            elo_max = player.elo_max
            total_matches = player.total_matches
            rank_facbam = player.rank_facbam
        else:
            elo = req_elo(nickname_actual)
            
            # Проверка: если не удалось получить elo
            if elo == 0:
                bot.send_message(
                    user.chat_id,
                    f'❌ Не удалось получить данные о рейтинге игрока. Возможно, профиль не имеет CS2 статистики. Нахуй ты его ищешь?'
                )
                return
        
            bot.send_message(
                user.chat_id,
                'Скоро будет готов результат. В среднем это занимает максимум 20 секунд.' 
            )

            total_matches = req_total_matches(player_id)
            matches = req_last_matches(player_id, 30)
            
            # Проверка: если нет матчей
            if not matches:
                bot.send_message(
                    user.chat_id,
                    f'❌ Не удалось найти матчи игрока {nickname_actual}. Возможно, игрок не играл в CS2 или профиль скрыт, долбень.'
                )
                return

            avg_kills, avg_deaths, avg_assists, kd, kr, adr, hs = calculate_average_stats(matches)
            avatar = req_faceit_avatar(nickname_actual)
            elo_max = req_elo_max(player_id)
            
            update_player(
                player_id, 
                nickname=nickname_actual, 
                last_match=last_match, 
                avatar=avatar, 
                elo=elo, 
                avg_kills=avg_kills, 
                avg_deaths=avg_deaths, 
                avg_assists=avg_assists, 
                kd=kd, 
                kr=kr, 
                adr=adr, 
                hs=hs,
                elo_max=elo_max,
                total_matches=total_matches
            )
            
            
            player = get_player_info(user.player_id)
            
            if player.change_rank == 1:
                rank_facbam, change_rank = get_rank(player.avg_kills, player.kd, player.adr, player.rank_facbam)
                if change_rank:            
                    update_player(
                        player_id, 
                        rank_facbam=rank_facbam
                    )
                
                player = get_player_info(user.player_id)
            
            rank_facbam = player.rank_facbam
        
        if avatar:                    
            bot.send_photo(
                chat_id=user.chat_id,
                photo=avatar, 
                caption=f'Никнейм: {nickname_actual}\nАктуальное elo: {elo}\nK/D/A: {avg_kills}/{avg_deaths}/{avg_assists}\nKD: {kd}\nKR: {kr}\nADR: {adr}\nHS%: {hs}\nМаксимальое elo: {elo_max}\nОбщее кол-во матчей: {total_matches}\n\nОценка пользователей facbam: {player.rating} ({player.count_rating} кол-во оценок)\n\nЗвание: {rank_facbam}',
                reply_markup=menu_markup
            )
        else:
            bot.send_message(
                user.chat_id,
                f'Никнейм: {nickname_actual}\nАктуальное elo: {elo}\nK/D/A: {avg_kills}/{avg_deaths}/{avg_assists}\nKD: {kd}\nKR: {kr}\nADR: {adr}\nHS%: {hs}\nМаксимальое elo: {elo_max}\nОбщее кол-во матчей: {total_matches}\n\nОценка пользователей facbam: {player.rating} ({player.count_rating} кол-во оценок)\n\nЗвание: {rank_facbam}',
                reply_markup=menu_markup
            )