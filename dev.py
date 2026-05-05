import logging
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.enums import ParseMode
from config import BOT_TOKEN, SMARTLINK_URL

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

# Локальный запуск с polling (для разработки)
async def main():
    """
    Запуск бота с polling режимом (для локального тестирования).
    """
    try:
        logger.info("🤖 Бот запущен в режиме polling")
        logger.info("Отправьте команду /start боту в Telegram")
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Бот остановлен пользователем")
