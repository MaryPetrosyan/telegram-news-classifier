
import telebot
import pickle
import os

from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)



with open("g_model.pkl", "rb") as file:
    grid = pickle.load(file)


categories = {
    0: "Россия",
    1: "Экономика",
    2: "Силовые структуры",
    3: "Бывший СССР",
    4: "Спорт",
    5: "Забота о себе",
    6: "Строительство / Дом",
    7: "Путешествия",
    8: "Наука и техника"
}


@bot.message_handler(commands=["start"])
def run_bot(message):

    bot.send_message(
        message.chat.id,
        "👋 Здравствуйте!\n\n"
        "Отправьте мне текст новости, "
        "и я определю её категорию."
    )


@bot.message_handler(func=lambda message: True)
def classify_news(message):

    text = message.text.strip()

    if not text:
        bot.send_message(
            message.chat.id,
            "❗ Пожалуйста, отправьте текст новости."
        )
        return

    bot.send_message(
        message.chat.id,
        "⏳ NLP-модель обрабатывает текст..."
    )

    try:

        # Prediction
        prediction = grid.predict([text])[0]

        # Convert number to category
        topic = categories[int(prediction)]

        bot.send_message(
            message.chat.id,
            f"📰 Категория новости: {topic}"
        )

    except Exception as e:

        bot.send_message(
            message.chat.id,
            f"❌ Произошла ошибка:\n{e}"
        )


bot.infinity_polling()
