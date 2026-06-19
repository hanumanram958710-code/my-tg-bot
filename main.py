import os
import telebot
from flask import Flask
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# Bot Token aur QR Link setup
BOT_TOKEN = os.environ.get('8762151752:AAHjgZgEfg_XR9UfSMNNqNApFIgL5XqkeD8')
QR_IMAGE_URL = "https://i.postimg.cc/8PtTqyvt/IMG-20260619-113022-205.jpg" 

bot = telebot.TeleBot(BOT_TOKEN)
server = Flask(__name__)

# 1. Jab koi /start, /buy, ya /price karega to aapki di hui Price List dikhegi
@bot.message_handler(commands=['start', 'buy', 'price', 'payment'])
def send_price_list(message):
    price_text = (
        "👋 **Welcome to Our Shop!**\n\n"
        "💰 **Hamari Price List Niche Hai:**\n\n"
        "⏱ 3 DAY ➔ 50 RS ✅\n"
        "⏱ 7 DAY ➔ 100 RS ✅\n"
        "⏱ 14 DAY ➔ 200 RS ✅\n"
        "⏱ 30 DAY ➔ 300 RS ✅\n"
        "👑 FULL SEASON ➔ 400 RS ✅\n\n"
        "👉 **Kaise Kharidein?** Niche diye gaye **Pay Now** button par click karke QR code lein aur payment karein."
    )
    
    # Niche button setup
    markup = InlineKeyboardMarkup()
    pay_button = InlineKeyboardButton(text="💳 Pay Now (Get QR Code)", callback_data="send_qr")
    markup.add(pay_button)
    
    bot.send_message(message.chat.id, price_text, reply_markup=markup, parse_mode="Markdown")

# 2. Jab customer "Pay Now" button par click karega, tab QR code jayega
@bot.callback_query_handler(func=lambda call: call.data == "send_qr")
def callback_query(call):
    welcome_text = (
        "💳 **Payment QR Code**\n\n"
        "1. Is QR code ko scan karke payment karein.\n"
        "2. Payment hone ke baad **Screenshot** aur apna **Name/Uername** isi chat me send karein.\n"
        "3. Hum jald se jald aapka order deliver kar denge! 🙏"
    )
    try:
        # Purane message ko delete karke QR send karega taaki chat clean rahe
        bot.delete_message(call.message.chat.id, call.message.message_id)
        bot.send_photo(call.message.chat.id, QR_IMAGE_URL, caption=welcome_text, parse_mode="Markdown")
    except Exception as e:
        bot.send_message(call.message.chat.id, "QR Code load nahi ho paa raha hai, kripya thoda intezar karein.")

# Render ko active rakhne ke liye web server
@server.route("/")
def webhook():
    return "Bot is Running!", 200

if __name__ == "__main__":
    import threading
    threading.Thread(target=bot.infinity_polling).start()
    
    port = int(os.environ.get("PORT", 5000))
    server.run(host="0.0.0.0", port=port)
