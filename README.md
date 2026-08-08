# Telegram News Classifier

A Python Telegram bot that uses Natural Language Processing (NLP) and a trained machine learning model to automatically classify news articles into different categories.

## Features

* 🤖 Telegram bot built with Python
* 🧠 NLP-based news classification
* 📊 Machine learning model trained for news categorization
* 📰 Classifies news into 9 categories
* 🇷🇺 Russian-language bot interface
* 🔐 Uses `.env` to securely store the Telegram Bot Token

## News Categories

The model can classify news into the following categories:

* 🇷🇺 Россия
* 💰 Экономика
* 🚔 Силовые структуры
* 🌍 Бывший СССР
* ⚽ Спорт
* ❤️ Забота о себе
* 🏠 Строительство / Дом
* ✈️ Путешествия
* 🔬 Наука и техника

## Technologies

* Python
* Telegram Bot API
* pyTelegramBotAPI
* Scikit-learn
* NLP
* TF-IDF
* Pickle
* python-dotenv

## How It Works

The user sends a news article to the Telegram bot.

```text
News text
    ↓
TF-IDF preprocessing
    ↓
Machine Learning Model
    ↓
Predicted category
    ↓
Telegram response
```

For example:

```text
User:
В стране наблюдается рост промышленного производства...

Bot:
📰 Категория новости: Экономика
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/telegram-news-classifier.git
cd telegram-news-classifier
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project directory:

```env
TOKEN=YOUR_TELEGRAM_BOT_TOKEN
```

The `.env` file should not be uploaded to GitHub.

Make sure `.env` is included in `.gitignore`:

```gitignore
.env
venv/
__pycache__/
```

## Model

The trained model is stored locally as:

```text
g_model.pkl
```

If the model is excluded from the repository using `.gitignore`, it must be provided separately before running the bot.

## Running the Bot

Run:

```bash
python NewsClassifierBot.py
```

Then open your Telegram bot and send a news article.

## Project Structure

```text
telegram-news-classifier/
│
├── NewsClassifierBot.py
├── requirements.txt
├── README.md
├── .gitignore
├── g_model.pkl
└── .env
```

> `.env` and other sensitive files should not be committed to the repository.

## Future Improvements

* Add support for more news categories
* Improve classification accuracy
* Add multilingual input support
* Add confidence scores for predictions
* Deploy the bot to a cloud server
* Improve NLP preprocessing

## License

This project is created for educational and portfolio purposes.

