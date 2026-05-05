# Telegram-бот на aiogram 3.x

Готовый к развёртыванию Telegram-бот с поддержкой webhook для хостинга (Render, Heroku).

## 🚀 Возможности

- ✅ Реагирует на команду `/start`
- ✅ Отправляет текст приветствия
- ✅ Добавляет кнопку с внешней ссылкой (Smartlink Datify)
- ✅ Работает стабильно на хостинге (webhook)
- ✅ Использует переменные окружения для токена
- ✅ Логирует все ошибки в файл
- ✅ Запускается через uvicorn

## 📋 Структура проекта

```
telegram-bot/
├── main.py           # Основной файл бота с webhook
├── config.py         # Конфигурация и переменные окружения
├── requirements.txt  # Зависимости Python
├── .env             # Переменные окружения (не коммитить!)
├── .env.example     # Пример переменных окружения
├── Procfile         # Конфигурация для Heroku
├── runtime.txt      # Версия Python для Heroku
└── bot.log          # Логи (создаётся автоматически)
```

## 🔧 Установка локально

### 1. Клонируйте/скачайте проект

### 2. Установите зависимости

```bash
pip install -r requirements.txt
```

### 3. Создайте файл `.env`

Скопируйте `.env.example` в `.env` и заполните значения:

```bash
cp .env.example .env
```

Отредактируйте `.env`:
```
BOT_TOKEN=your_actual_bot_token
SMARTLINK_URL=https://your-smartlink-url
WEBHOOK_HOST=https://your-domain.com
PORT=8000
```

### 4. Получите токен бота

1. Откройте Telegram
2. Найдите `@BotFather`
3. Напишите `/newbot`
4. Следуйте инструкциям
5. Скопируйте токен в `.env`

### 5. Запустите бота локально

**Для локального тестирования (polling):**

Отредактируйте `main.py` - измените webhook на polling (заменьте последнюю часть):

```python
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
```

Затем запустите:
```bash
python main.py
```

**Для webhook (требует HTTPS):**

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## 🌐 Развёртывание на Heroku

### 1. Установите Heroku CLI

https://devcenter.heroku.com/articles/heroku-cli

### 2. Инициализируйте Git репозиторий

```bash
git init
git add .
git commit -m "Initial commit"
```

### 3. Создайте приложение на Heroku

```bash
heroku login
heroku create your-app-name
```

### 4. Установите переменные окружения

```bash
heroku config:set BOT_TOKEN=your_bot_token
heroku config:set SMARTLINK_URL=https://your-smartlink-url
heroku config:set WEBHOOK_HOST=https://your-app-name.herokuapp.com
```

### 5. Разверните код

```bash
git push heroku main
```

### 6. Проверьте логи

```bash
heroku logs --tail
```

## 🎯 Развёртывание на Render

### 1. Загрузите код на GitHub

```bash
git remote add origin https://github.com/your-username/your-repo.git
git push -u origin main
```

### 2. Создайте новое веб-приложение на Render

1. Откройте https://dashboard.render.com/
2. Нажмите "New +" → "Web Service"
3. Подключите свой GitHub репозиторий
4. Выберите репозиторий

### 3. Настройте приложение

- **Name:** your-bot-name
- **Environment:** Python 3
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `python main.py`

### 4. Добавьте переменные окружения

В разделе "Environment":
```
BOT_TOKEN=your_bot_token
SMARTLINK_URL=https://your-smartlink-url
WEBHOOK_HOST=https://your-app-name.onrender.com
PORT=8000
```

### 5. Разверните

Нажмите "Deploy" и дождитесь завершения.

## 📝 Логирование

Все логи сохраняются в файл `bot.log`:

```bash
tail -f bot.log
```

## 🐛 Решение проблем

### Бот не отвечает

1. Проверьте, установлен ли токен в `.env`
2. Убедитесь, что webhook URL правильный
3. Смотрите логи: `python main.py` или `heroku logs --tail`

### Webhook ошибка

Убедитесь, что `WEBHOOK_HOST` указан с `https://` и совпадает с доменом хостинга.

### ImportError: aiogram

```bash
pip install -r requirements.txt
```

## 📚 Полезные ссылки

- [aiogram документация](https://docs.aiogram.dev/en/latest/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [Heroku docs](https://devcenter.heroku.com/)
- [Render docs](https://render.com/docs)

## 📄 Лицензия

MIT

---

**Автор:** Создано с помощью aiogram 3.x

Вопросы? Читайте логи и документацию! 🚀
