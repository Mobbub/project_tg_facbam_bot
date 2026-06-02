import logging

from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup

from telegram_bot.db.crud import get_user_info, get_comments_player, add_comment, log_event

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

handler = logging.StreamHandler()
formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
handler.setFormatter(formatter)
logger.addHandler(handler)

TELEGRAM_LIMIT = 4000


def calculate_comments_page(comments, page):
    if not comments:
        markup = InlineKeyboardMarkup()

        markup.add(
            InlineKeyboardButton(
                "✍️ Оставить комментарий",
                callback_data="add_comment"
            )
        )

        return (
            "У данного игрока нет комментариев.\n"
            "Стань первым, кто это сделает!",
            markup
        )

    pages = []
    current_text = ""

    for comment in comments:
        block = (
            f"Комментарий №{comment.id_comment}\n"
            f"{comment.text_comment}\n\n"
        )

        if len(current_text + block) > TELEGRAM_LIMIT:
            pages.append(current_text)
            current_text = block
        else:
            current_text += block

    if current_text:
        pages.append(current_text)

    page = max(0, min(page, len(pages) - 1))

    text = pages[page]

    text += (
        f"\nСтраница {page + 1}/{len(pages)}"
    )

    markup = InlineKeyboardMarkup(row_width=3)

    buttons = []

    if page > 0:
        buttons.append(InlineKeyboardButton("⬅", callback_data=f"comments_page_{page - 1}"))

    buttons.append(InlineKeyboardButton("➕", callback_data="add_comment"))

    if page < len(pages) - 1:
        buttons.append(
            InlineKeyboardButton("➡", callback_data=f"comments_page_{page + 1}"))

    if buttons:
        markup.row(*buttons)

    return text, markup


def register_handlers(bot):

    @bot.callback_query_handler(func=lambda call: call.data in ["comments", "back_comments"])
    def comments(call):
        logger.info(
            f"Comments opened by "
            f"{call.message.chat.id}"
        )
        
        log_event(
            chat_id=call.message.chat.id,
            username=call.from_user.username,
            event_type="button",
            event_name="comments"
        )
        
        user = get_user_info(call.message.chat.id)

        comments_player = get_comments_player(user.player_id)

        text, markup = calculate_comments_page(comments_player, 0)

        bot.send_message(
            user.chat_id,
            text,
            reply_markup=markup
        )

    @bot.callback_query_handler(func=lambda call: call.data.startswith("comments_page_"))
    def comments_page(call):
        logger.info(
            f"Switch comments page "
            f"{call.message.chat.id}"
        )

        user = get_user_info(call.message.chat.id)

        page = int(call.data.split("_")[-1])

        comments_player = get_comments_player(user.player_id)

        text, markup = calculate_comments_page(comments_player,page)

        bot.edit_message_text(
            chat_id=user.chat_id,
            message_id=call.message.message_id,
            text=text,
            reply_markup=markup
        )

    @bot.callback_query_handler(func=lambda call: call.data == "add_comment")
    def add_comment_call(call):
        logger.info(
            f"Add comment start "
            f"{call.message.chat.id}"
        )
        
        log_event(
            chat_id=call.message.chat.id,
            username=call.from_user.username,
            event_type="button",
            event_name="add_comment"
        )
        
        msg = bot.send_message(
            call.message.chat.id,
            (
                "Оставьте комментарий игроку.\n\n"
                "Максимум: 500 символов."
            )
        )

        bot.register_next_step_handler(
            msg,
            get_comment
        )

    def get_comment(message):
        comment = message.text.strip()

        user = get_user_info(message.chat.id)

        if len(comment) > 500:
            bot.send_message(
                user.chat_id,
                (
                    "❌ Комментарий слишком длинный.\n"
                    "Максимум 500 символов."
                )
            )
            return

        result = add_comment(user.chat_id, user.player_id, comment)

        markup = InlineKeyboardMarkup()

        markup.add(InlineKeyboardButton("Назад к комментариям", callback_data="back_comments"))

        if result:
            bot.send_message(
                user.chat_id,
                (
                    "✅ Спасибо за ваш комментарий!\n"
                    "Игроку будет приятно "
                    "его прочитать."
                ),
                reply_markup=markup
            )
        else:
            bot.send_message(
                user.chat_id,
                (
                    "❌ Ошибка при "
                    "сохранении комментария."
                ),
                reply_markup=markup
            )