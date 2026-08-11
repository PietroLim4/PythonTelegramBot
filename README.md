# 🤖 DaylyInfoBot

**DaylyInfoBot** is a Telegram bot built with Python that provides weather information and currency exchange rates directly through Telegram.

The bot allows each user to save their own city and receive a personalized daily summary with weather and currency information.

🌤️ **Weather**
💰 **Currency**
📅 **Daily Summary**

### 🤖 Use the bot

**[@DaylyInfoBot](https://t.me/DaylyInfoBot)**

---

## ✨ Current Features

### 🌤️ Weather

The bot provides weather information based on the user's saved location.

Currently available:

* Current temperature
* Weather condition
* Chance of rain
* Humidity
* Maximum and minimum temperature
* Wind speed
* Location and country
* Individual location for each user

The user's location can be defined or changed using `/local`.

Example:

```text
/local

São Paulo

✅ Cidade definida como São Paulo!
```

After defining a location:

```text
/clima
```

Example response:

```text
🌤️ Clima em São Paulo - Brazil

🌡️ Temperatura: 22.7°C
☁️ Condição: Ensolarado
🌧️ Chance de chuva: 17%
💧 Umidade: 68%
```

---

### 💰 Currency

The bot provides current exchange rates for selected currencies.

Currently supported:

* 🇺🇸 USD
* 🇪🇺 EUR

Example:

```text
/cotacao

💰 COTAÇÕES

🇺🇸 USD → R$ 5.07
🇪🇺 EUR → R$ 5.87
```

---

### 📅 Daily Summary

The bot can automatically send a personalized daily summary containing weather and currency information.

Each user can:

* Enable or disable the daily summary
* Choose their own delivery time
* Receive weather information based on their saved location

The default delivery time is **08:00**.

Example:

```text
🌅 BOM DIA!

🌤️ CLIMA — São Paulo

🌡️ 22.7°C
☁️ Ensolarado
💧 Umidade: 68%
🌧️ Chuva: 17%

━━━━━━━━━━━━━━

💰 COTAÇÕES

🇺🇸 USD → R$ 5.07
🇪🇺 EUR → R$ 5.87
```

---

## 📋 Main Commands

| Command      | Description                                     |
| ------------ | ----------------------------------------------- |
| `/start`     | Starts the bot                                  |
| `/clima`     | Shows the weather for your saved city           |
| `/cotacao`   | Shows current currency exchange rates           |
| `/hoje`      | Shows the complete weather and currency summary |
| `/local`     | Defines or changes your city                    |
| `/diario`    | Shows the daily summary status                  |
| `/ativar`    | Activates the daily summary                     |
| `/desativar` | Deactivates the daily summary                   |
| `/horario`   | Changes the daily summary time                  |
| `/ajuda`     | Shows the available commands                    |

---

## 🗄️ Database

DaylyInfoBot uses **SQLite** to store user-specific settings.

The database stores:

* Telegram user ID
* Preferred city
* Daily summary status
* Daily summary time

Each user is identified by their unique Telegram user ID.

The database is generated locally and is not committed to the repository.

---

## 🛠️ Technologies

* **Python**
* **python-telegram-bot**
* **Requests**
* **WeatherAPI**
* **python-dotenv**
* **SQLite**

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/PietroLim4/PythonTelegramBot.git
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

> ⚠️ Never commit or share your API keys or Telegram bot token.

### 5. Run the bot

```bash
python main.py
```

The bot will start listening for Telegram messages.

---

## 🔮 Future Development

Possible improvements for future versions include:

* [ ] 🌦️ Add weather images based on current conditions
* [ ] 📊 Add more weather information
* [ ] 💰 Expand currency information
* [ ] 🎛️ Add Telegram buttons and interactive menus
* [ ] ⚠️ Improve error handling
* [ ] 📱 Improve the overall Telegram user experience
* [ ] 📰 Expand the daily summary with additional information

---

## 📚 What I'm Learning

This project is being developed as a practical learning project to practice:

* Python
* REST APIs
* JSON data
* Telegram bots
* Asynchronous programming
* Environment variables
* External libraries
* SQLite
* SQL
* Database integration
* User-specific data management
* Task scheduling
* Timezones
* Error handling
* Git and GitHub
* Deployment

---

## 🎯 Project Goal

The goal of DaylyInfoBot is to evolve from a simple API experiment into a personalized Telegram assistant that delivers useful information directly to each user.

The current version focuses on two main categories:

**🌤️ Weather + 💰 Currency**

with personalized locations and automatic daily summaries.

---

**DaylyInfoBot**
*Useful information, every day.*
