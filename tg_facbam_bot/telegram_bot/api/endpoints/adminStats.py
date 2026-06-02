import logging, os
from dotenv import find_dotenv, load_dotenv

from telegram_bot.db.crud import get_stats

logger = logging.getLogger(__name__)

load_dotenv(find_dotenv(usecwd=True))  # Load environment variables from .env file
ADMINS_ID = os.getenv("ADMINS_ID").split(',')

print(100, ADMINS_ID)

def register_handlers(bot):
    @bot.message_handler(commands=["stats"])
    def stats_handler(message):
        if str(message.chat.id) not in ADMINS_ID:
            return

        stats = get_stats()

        if not stats:
            bot.send_message(
                message.chat.id,
                "Ошибка получения статистики"
            )
            return

        buttons_text = ""

        for button, count in stats[
            "popular_buttons"
        ]:
            buttons_text += (
                f"• {button}: {count}\n"
            )

        text = (
            f"📊 Статистика бота\n\n"

            f"💬 Сообщений сегодня: "
            f"{stats['messages_today']}\n"

            f"👤 Уникальных пользователей сегодня: "
            f"{stats['unique_users_today']}\n"

            f"🧑 Всего пользователей: "
            f"{stats['total_users']}\n"

            f"🔥 Пользовались ботом сегодня: "
            f"{stats['active_today']}\n\n"

            f"🔍 Поиск игроков сегодня: "
            f"{stats['find_player_today']}\n"

            f"🎰 Скролл игроков сегодня: "
            f"{stats['scroll_players_today']}\n\n"

            f"🏆 Популярные кнопки:\n"
            f"{buttons_text}"
        )

        bot.send_message(
            message.chat.id,
            text
        )