from telebot import TeleBot
import prices 
from dotenv import load_dotenv
import os

load_dotenv()

TOKEN = os.getenv('TOKEN')
bot = TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    message_text = "Welcome! Send me a laptop or mobile model, and I'll fetch the prices for you."
    bot.send_message(message.chat.id, message_text)

@bot.message_handler(func=lambda message: True)
def get_prices(message):
    model = message.text  
    try:

        nout_am_price = prices.nout_am(model)
        mobile_center_price = prices.mobile_center(model)
        if nout_am_price in 'Error':
            response = f'MobileCenter.am: {mobile_center_price}'
        elif mobile_center_price in 'Error':
            response = f'Nout.am: {nout_am_price}'
        else:
            response = f"Prices for {model}:\nNout.am: {nout_am_price}\nMobileCenter.am: {mobile_center_price}"
    except Exception as e:
        response = f"Error fetching prices: {e}"

    bot.send_message(message.chat.id, response)

bot.polling(none_stop=True)
