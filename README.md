# 🤖 DaylyInfoBot

**DaylyInfoBot** is a Telegram bot built with Python that provides weather information and currency exchange rates directly through Telegram.

The project is currently under development, starting with basic API integration and Telegram commands, with plans to evolve into a personalized daily information assistant.

## ✨ Current Features

### 🌤️ Weather

The bot can retrieve weather information for a location provided by the user.

Currently available:

* Current temperature
* Weather condition
* Chance of rain
* Humidity
* Maximum and minimum temperature
* Wind speed
* Location and country

Example:

```text
/clima São Paulo

🌤️ Clima em São Paulo - Brazil

🌡️ Temperatura: 22.7°C
☁️ Condição: Ensolarado
🌧️ Chance de chuva: 17%
💧 Umidade: 68%
```

### 💰 Currency

The bot can retrieve currency exchange rates.

Currently supported:

* 🇺🇸 USD
* 🇪🇺 EUR

Example:

```text
/cotacao

💰 COTAÇÕES

🇺🇸 USD → R$~5.07
🇪🇺 EUR → R$~5.87
```

### 📰 Daily Summary

The `/hoje` command combines weather and currency information into a single message.

```text
/hoje

🌤️ 09/08/2026 — São Paulo

━━━━━━━━━━━━━━

🌡️ CLIMA

22.7°C
⬆️ 25.7°C   ⬇️ 16.7°C
☁️ Ensolarado
💧 68%
💨 16.9 km/h
🌧️ 17%

━━━━━━━━━━━━━━

💰 COTAÇÕES

🇺🇸 USD → R$~5.07
🇪🇺 EUR → R$~5.87

```

## 🛠️ Technologies

* **Python**
* **python-telegram-bot**
* **Requests**
* **WeatherAPI**
* **python-dotenv**

## 📁 Project Structure

```text
PythonTelegramBot/
│
├── main.py
├── weather.py
├── currency.py
├── .env
├── .gitignore
└── README.md
```

### `main.py`

Responsible for the Telegram bot, commands, and message formatting.

### `weather.py`

Handles communication with the WeatherAPI and organizes the returned weather data.

### `currency.py`

Handles currency exchange rate requests and data processing.

### `.env`

Stores private API keys and the Telegram bot token.

> ⚠️ The `.env` file must never be committed to the repository.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/PythonTelegramBot.git
cd PythonTelegramBot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the `.env` file

Create a file named `.env` in the root of the project:

```env
TELEGRAM_TOKEN=your_telegram_token
WEATHER_KEY=your_weather_api_key
CURRENCY_KEY=your_currency_api_key
```

### 5. Run the bot

```bash
python main.py
```

The bot will start listening for Telegram messages.

## 📋 Available Commands

| Command           | Description                                     |
| ----------------- | ----------------------------------------------- |
| `/start`          | Introduces the bot and explains how to use it   |
| `/clima <cidade>` | Shows weather information for a location        |
| `/cotacao`        | Shows current currency exchange rates           |
| `/hoje`           | Shows weather and currency information together |

## 🔮 Future Development

The current version is only the foundation of the project.

Planned improvements include:

* [X] 🗄️ Add SQLite database for user data
* [X] 📍 Save each user's preferred location
* [X] 🔄 Add a command to change the saved location
* [ ] 📰 Improve the complete daily summary
* [ ] ⏰ Allow users to configure a daily summary time
* [ ] 🔔 Enable and disable automatic daily messages
* [ ] 🎛️ Add Telegram buttons and interactive menus
* [ ] ⚠️ Improve error handling and invalid location messages
* [ ] 🌦️ Add weather images based on current conditions
* [ ] 💰 Expand currency information
* [ ] 🌐 Deploy the bot so it can run continuously
* [ ] 📱 Improve the overall Telegram user experience

## 🎯 Project Goal

The goal of DaylyInfoBot is to evolve from a simple API experiment into a personalized Telegram assistant that automatically delivers useful information to each user.

The final concept is:

```text
Telegram
   │
   ↓
DaylyInfoBot
   │
   ├── 🌤️ Weather API
   ├── 💰 Currency API
   ├── 🗄️ User Database
   └── ⏰ Daily Scheduler
            │
            ↓
     Personalized daily
          summary
```

## 📚 What I'm Learning

This project is also being developed as a learning project to practice:

* Python
* REST APIs
* JSON data
* Telegram bots
* Environment variables
* External libraries
* Database integration
* Task scheduling
* Error handling
* Git and GitHub
* Deployment

---

**DaylyInfoBot**
*Useful information, every day.*
