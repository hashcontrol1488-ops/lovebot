import asyncio
from config import BOT_TOKEN
from aiogram import Bot

async def delete_webhook():
    """Удаляет webhook перед запуском polling"""
    bot = Bot(token=BOT_TOKEN)
    try:
        await bot.delete_webhook()
        print("✅ Webhook успешно удалён!")
    except Exception as e:
        print(f"❌ Ошибка при удалении webhook: {e}")
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(delete_webhook())
