import telebot

TOKEN = "8234285532:AAEfjLTxwhO--eKrNW_WPGInhEAqb0MKoH8"  # вставь токен от @BotFather
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda m: True)
def get_chat_id(message):
    chat_id = message.chat.id
    bot.reply_to(message, f"🆔 Chat ID: `{chat_id}`", parse_mode="Markdown")
    print(f"Chat ID: {chat_id}")

print("✅ Бот запущен. Напиши что-нибудь в группе или в личке с ботом.")
bot.infinity_polling()
