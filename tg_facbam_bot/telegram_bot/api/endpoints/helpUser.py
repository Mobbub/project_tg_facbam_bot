import logging.config
from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup

from telegram_bot.db.crud import get_user_info, log_event

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)

def register_handlers(bot):
    @bot.message_handler(func=lambda message: message.text == "Помощь")
    def help_handler(message):
        logger.info(f"Received message: {message.text} from chat {message.chat.id} ({message.from_user.username})")
        
        user = get_user_info(message.chat.id)
        
        log_event(
            chat_id=message.chat.id,
            username=message.from_user.username,
            event_type="message",
            event_name="Помощь"
        )
        
        markup = InlineKeyboardMarkup()

        markup.add(
            InlineKeyboardButton("💬 Наше комьюнити", url="https://t.me/facbam_com"),
        )

        bot.send_message(
            user.chat_id,
            "Если у вас возник вопрос или вы нашли баг или у вас есть предложение по улучшению данного бота, то присоединяйтесь в нашу беседу\nВам там ответят\n\n 👇",
            reply_markup=markup
        )