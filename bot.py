import os
import requests
import telebot

BOT_TOKEN = os.getenv("BOT_TOKEN")
API_KEY = os.getenv("API_KEY")

bot = telebot.TeleBot(BOT_TOKEN)

running = False

@bot.message_handler(commands=['start'])
def start(message):
    global running
    running = True
    bot.reply_to(message, "Bot Started!")

@bot.message_handler(commands=['stop'])
def stop(message):
    global running
    running = False
    bot.reply_to(message, "Bot Stopped!")

bot.infinity_polling()
