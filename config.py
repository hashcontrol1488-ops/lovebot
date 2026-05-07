import os
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
load_dotenv()

# Токен бота Telegram
BOT_TOKEN = os.getenv("BOT_TOKEN")

# URL сервиса Smartlink Datify
SMARTLINK_URL = os.getenv("SMARTLINK_URL")

# Проверяем, что токен установлен
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не установлен! Установите переменную окружения BOT_TOKEN")

if not SMARTLINK_URL:
    raise ValueError("SMARTLINK_URL не установлен! Установите переменную окружения SMARTLINK_URL")
