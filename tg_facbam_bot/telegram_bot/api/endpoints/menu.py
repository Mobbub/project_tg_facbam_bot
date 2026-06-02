import logging.config
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

from telegram_bot.db.crud import get_user_info, update_user, log_event

# Set up logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)

def create_menu_markup():
    menu_markup = ReplyKeyboardMarkup(resize_keyboard=True)
    menu_markup.add(
        KeyboardButton('Скролл игроков'),
        KeyboardButton('Найти игрока')
    )
    menu_markup.add(
        KeyboardButton('Помощь')
    )
    return menu_markup

menu_markup = create_menu_markup()

def register_handlers(bot):
    @bot.message_handler(commands=["start", "menu"])
    def menu(message):
        user = get_user_info(message.chat.id)
        
        if user is None:
            update_user(message.chat.id)

        logger.info(f"Received message: {message.text} from chat {message.chat.id} ({message.from_user.username})")

        log_event(
            chat_id=message.chat.id,
            username=message.from_user.username,
            event_type="message",
            event_name="/start"
        )
        
        bot.send_message(
            message.chat.id, 
            "Выберите действие", 
            reply_markup=menu_markup
        )
            
    