import os
import telebot
from telebot.types import Message

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("BOT_TOKEN topilmadi")

bot = telebot.TeleBot(TOKEN)

games = {}

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "🃏 Durak o‘yiniga xush kelibsiz!\n"
        "Guruhda /new yozib yangi o‘yin boshlang.\n"
        "Ikkinchi o‘yinchi /join yozsin."
    )

@bot.message_handler(commands=["new"])
def new_game(message):
    chat = message.chat.id
    games[chat] = {
        "players": [message.from_user.id]
    }
    bot.reply_to(message, "🃏 O‘yin yaratildi! Ikkinchi o‘yinchi /join yozsin.")

@bot.message_handler(commands=["join"])
def join_game(message):
    chat = message.chat.id
    if chat not in games:
        bot.reply_to(message, "Avval /new yozing.")
        return

    players = games[chat]["players"]
    if message.from_user.id in players:
        bot.reply_to(message, "Siz allaqachon o‘yindasiz.")
        return
    if len(players) >= 2:
        bot.reply_to(message, "O‘yinchilar soni to‘ldi.")
        return

    players.append(message.from_user.id)
    bot.reply_to(message, "🎮 Ikki o‘yinchi yig‘ildi! O‘yin boshlandi.")

@bot.message_handler(func=lambda message: True)
def other(message):
    bot.reply_to(message, "Buyruqlar: /start, /new, /join")

bot.infinity_polling()
