
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "9100466388:AAHqCMPcllZ9yXbRjmzi2yNZHZp7DqROEag"
ADMIN_ID = 8906620506

bot = telebot.TeleBot(TOKEN)

users = {}

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "⭐ TELEGRAM PREMIUM SHOP\n\n"
        "Telegram username'ingizni yuboring.\n"
        "Masalan: @username"
    )
    bot.register_next_step_handler(message, get_username)

def get_username(message):
    username = message.text.strip()

    if not username.startswith("@") or len(username) < 2:
        bot.send_message(message.chat.id, "❌ Username noto‘g‘ri. Qaytadan /start bosing.")
        return

    users[message.chat.id] = username

    keyboard = InlineKeyboardMarkup()
    keyboard.add(InlineKeyboardButton("⭐ 3 oy", callback_data="3"))
    keyboard.add(InlineKeyboardButton("⭐ 6 oy", callback_data="6"))
    keyboard.add(InlineKeyboardButton("⭐ 12 oy", callback_data="12"))

    bot.send_message(
        message.chat.id,
        f"Username: {username}\n\nPremium muddatini tanlang:",
        reply_markup=keyboard
    )

@bot.callback_query_handler(func=lambda call: call.data in ["3", "6", "12"])
def order(call):
    username = users.get(call.message.chat.id)

    if not username:
        bot.answer_callback_query(call.id, "Avval /start bosing")
        return

    bot.answer_callback_query(call.id, "Buyurtma yuborildi!")

    bot.send_message(
        call.message.chat.id,
        "✅ Buyurtmangiz adminga yuborildi!"
    )

    bot.send_message(
        ADMIN_ID,
        f"⭐ YANGI BUYURTMA\n\n"
        f"Username: {username}\n"
        f"Premium: {call.data} oy\n"
        f"User ID: {call.message.chat.id}"
    )

print("BOT ISHLADI!")
bot.infinity_polling()
