import logging.config
import os
import telebot
from dotenv import find_dotenv, load_dotenv
from omegaconf import OmegaConf

from telegram_bot.api.endpoints import helpUser, menu, scrollPlayers, findPlayer, evaluate, comment, adminStats

# Set up logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)

load_dotenv(find_dotenv(usecwd=True))  # Load environment variables from .env file
TOKEN = os.getenv("BOT_TOKEN")

if TOKEN is None:
    logger.error("BOT_TOKEN is not set in the environment variables.")
    exit(1)

import telebot.apihelper

telebot.apihelper.proxy = {
    "https": "socks5h://singbox:1080"
}

bot = telebot.TeleBot(TOKEN, parse_mode=None)
bot.set_chat_menu_button()

menu.register_handlers(bot) #
helpUser.register_handlers(bot) #
scrollPlayers.register_handlers(bot) #
findPlayer.register_handlers(bot) #
evaluate.register_handlers(bot) #
comment.register_handlers(bot) 
adminStats.register_handlers(bot)

def start_bot():
    logger.info(f"bot `{str(bot.get_me().username)}` has started")
    bot.infinity_polling()