import os
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
load_dotenv()

# Токен бота Telegram
BOT_TOKEN = os.getenv("BOT_TOKEN")

# URL сервиса Smartlink Datify
SMARTLINK_URL = os.getenv("SMARTLINK_URL")

# Настройки для webhook (для хостинга)
WEBHOOK_HOST = os.getenv("WEBHOOK_HOST", "localhost")
WEBHOOK_PATH = os.getenv("WEBHOOK_PATH", "/webhook")
WEBHOOK_URL = f"{WEBHOOK_HOST}{WEBHOOK_PATH}"

# Порт для uvicorn
PORT = int(os.getenv("PORT", 8000))

# Проверяем, что токен установлен
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не установлен! Установите переменную окружения BOT_TOKEN")

if not SMARTLINK_URL:
    raise ValueError("SMARTLINK_URL не установлен! Установите переменную окружения SMARTLINK_URL")
