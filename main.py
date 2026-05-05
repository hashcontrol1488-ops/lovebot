import logging
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.enums import ParseMode
from aiohttp import web
from config import BOT_TOKEN, SMARTLINK_URL, WEBHOOK_URL, PORT, WEBHOOK_PATH

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bot.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Обработчик команды /start
@dp.message(F.text == "/start")
async def start(message: types.Message):
    """
    Обработчик команды /start.
    Отправляет приветственное сообщение с кнопкой на сервис.
    """
    try:
        text = (
            "Привет! 👋\n\n"
            "Это тот самый сервис, о котором я говорил в историях.\n"
            "Он помогает многим, кто пережил расставание, предательство или просто чувствует одиночество.\n\n"
            "Не обещаю чудес, но иногда достаточно одного тёплого диалога, чтобы день стал легче.\n\n"
            "Ниже оставил ссылку, если хочешь попробовать."
        )

        # Создаём кнопку с ссылкой
        button = InlineKeyboardButton(text="🔗 Открыть сервис", url=SMARTLINK_URL)
        keyboard = InlineKeyboardMarkup(inline_keyboard=[[button]])

        # Отправляем сообщение
        await message.answer(text, reply_markup=keyboard, parse_mode=ParseMode.HTML)
        logger.info(f"Сообщение отправлено пользователю {message.from_user.id}")
    except Exception as e:
        logger.error(f"Ошибка при обработке /start: {e}", exc_info=True)
        try:
            await message.answer("Произошла ошибка. Попробуйте позже.")
        except Exception as send_error:
            logger.error(f"Ошибка при отправке сообщения об ошибке: {send_error}")

# Обработчик для других сообщений
@dp.message()
async def echo(message: types.Message):
    """
    Обработчик для прочих сообщений.
    """
    try:
        await message.answer(
            "Спасибо за сообщение! 😊\n\n"
            "Для начала используйте команду /start"
        )
        logger.info(f"Эхо-ответ отправлен пользователю {message.from_user.id}")
    except Exception as e:
        logger.error(f"Ошибка при отправке эхо-ответа: {e}", exc_info=True)

# Обработчик ошибок
@dp.error()
async def error_handler(update, exception):
    """
    Логирование всех ошибок диспетчера.
    """
    logger.error(f"Ошибка диспетчера: {exception}", exc_info=True)

# Webhook обработчик
async def handle_webhook(request):
    """
    Обработчик webhook запросов от Telegram.
    """
    try:
        data = await request.json()
        update = types.Update(**data)
        await dp.feed_update(bot, update)
        return web.Response(status=200)
    except Exception as e:
        logger.error(f"Ошибка при обработке webhook: {e}", exc_info=True)
        return web.Response(status=500)

# Инициализация webhook
async def on_startup(app):
    """
    Запуск webhook при старте приложения.
    """
    try:
        logger.info(f"Подключение webhook к {WEBHOOK_URL}")
        await bot.set_webhook(url=WEBHOOK_URL)
        logger.info("Webhook успешно установлен")
    except Exception as e:
        logger.error(f"Ошибка при установке webhook: {e}", exc_info=True)

async def on_shutdown(app):
    """
    Остановка webhook при завершении приложения.
    """
    try:
        logger.info("Удаление webhook")
        await bot.delete_webhook()
        await bot.session.close()
        logger.info("Webhook удалён, сессия закрыта")
    except Exception as e:
        logger.error(f"Ошибка при удалении webhook: {e}", exc_info=True)

# Запуск через uvicorn
if __name__ == "__main__":
    # Создаём приложение aiohttp
    app = web.Application()
    
    # Регистрируем маршрут для webhook
    app.router.add_post(WEBHOOK_PATH, handle_webhook)
    
    # Регистрируем обработчики запуска и остановки
    app.on_startup.append(on_startup)
    app.on_shutdown.append(on_shutdown)
    
    logger.info(f"Запуск сервера на порту {PORT}")
    web.run_app(app, port=PORT, print=lambda *args: logger.info(" ".join(map(str, args))))
