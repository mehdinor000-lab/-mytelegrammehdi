import telebot

TOKEN = "توکن رباتت را اینجا قرار بده"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "سلام! به MEHDI AI TRADER خوش آمدی. 🤖")

@bot.message_handler(commands=['help'])
def help(message):
    bot.reply_to(message, "ربات تحلیلگر هوشمند بازار مالی مهدی آماده است.")

bot.infinity_polling()
