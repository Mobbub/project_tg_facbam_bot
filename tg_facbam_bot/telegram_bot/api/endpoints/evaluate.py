import logging.config
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup

from telegram_bot.db.crud import get_user_info, get_player_info, update_player, add_evaluate, check_evaluate, get_rating, log_event

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)

def create_rating_keyboard():
    markup = InlineKeyboardMarkup(row_width=5)
    
    buttons = []
    for i in range(1, 11):
        button = InlineKeyboardButton(str(i), callback_data=f"rating_{i}")
        buttons.append(button)
    
    markup.add(*buttons[:5])
    markup.add(*buttons[5:])
    
    return markup

rating_keyboard = create_rating_keyboard()

def register_handlers(bot):
    @bot.callback_query_handler(func=lambda call: call.data == "evaluate")
    def evaluate(call):
        logger.info(f"Received message: {call.message.text} from chat {call.message.chat.id} ({call.from_user.username})")

        user = get_user_info(call.message.chat.id)
        
        log_event(
            chat_id=call.message.chat.id,
            username=call.from_user.username,
            event_type="button",
            event_name="evaluate"
        )
        
        if check_evaluate(user.chat_id, user.player_id):
            rating = get_rating(user.chat_id, user.player_id)
            bot.send_message(
                user.chat_id, 
                f"Вы уже оценивали данного игрока.\nВаша оценка: {rating}!", 
            )
        else:
            player = get_player_info(user.player_id)
            
            bot.send_message(
                user.chat_id, 
                f"Как вы оцениваете игрока? (1-10)\n\nТекущая оценка игрока: {player.rating} ({player.count_rating} кол-во оценок)", 
                reply_markup=rating_keyboard
            )

    @bot.callback_query_handler(func=lambda call: call.data.startswith('rating_'))
    def add_rating(call):
        rating = int(call.data.split('_')[1])
        
        user = get_user_info(call.message.chat.id)
        
        log_event(
            chat_id=call.message.chat.id,
            username=call.from_user.username,
            event_type="button",
            event_name=f"rating_{rating}"
        )
               
        if check_evaluate(user.username, user.player_id):        
            bot.edit_message_text(
                chat_id=call.message.chat.id,
                message_id=call.message.id, 
                text=f"Вы уже оценивали данного игрока.\nВаша оценка: {rating}!"
            )
        else:
            player = get_player_info(user.player_id)
            sum_ratin = player.rating*player.count_rating
            
            new_ratin = (rating+sum_ratin)/(player.count_rating+1)
            
            add_evaluate(user.chat_id, user.player_id, rating)
            update_player(user.player_id, rating=new_ratin, count_rating=player.count_rating+1)
             
            bot.edit_message_text(
                chat_id=user.chat_id,
                message_id=call.message.id, 
                text=f"Спасибо за оценку {rating}! {player.nickname} будет очень рад)"
            )
