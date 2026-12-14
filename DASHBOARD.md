
# SINTAKSIS PROJECT DASHBOARD

## 🌐 Live URLs
- **Лендинг:** https://fantastic-fox-fa89a4.netlify.app
- **GitHub репо:** https://github.com/Zagruzchik/sintaksis-bot
- **Railway проект:** superb-connection (ID: 6ae58653-2004-45f7-b1e4-99ab5eb0b00e)

## 🔑 Ключи и токены
- **Telegram Bot Token:** (хранить в Railway variables как BOT_TOKEN)
- **Railway API Token:** rlwy_wksp_OUF2P1rTD5nWBOVEcs1RvOacJLHhQ7rH7s3sQSeH

## 📁 Файлы проекта
- `ai_founder/workspace/demo_booking_bot.py` — код Telegram бота
- `ai_founder/workspace/requirements.txt` — зависимости
- `ai_founder/workspace/outreach_kit.md` — шаблоны сообщений для клиентов
- `ai_founder/workspace/landing.html` — HTML лендинга

## 🚀 Railway API (для деплоя через Python)
```python
import requests
TOKEN = "rlwy_wksp_OUF2P1rTD5nWBOVEcs1RvOacJLHhQ7rH7s3sQSeH"
URL = "https://backboard.railway.com/graphql/v2"
PROJECT_ID = "6ae58653-2004-45f7-b1e4-99ab5eb0b00e"

# Создать сервис из GitHub:
mutation = '''
mutation {
  serviceCreate(input: {
    projectId: "%s"
    name: "sintaksis-bot"
    source: { repo: "https://github.com/Zagruzchik/sintaksis-bot" }
  }) { id name }
}''' % PROJECT_ID

r = requests.post(URL, json={"query": mutation}, headers={"Authorization": f"Bearer {TOKEN}"})
```

## 📋 Чеклист запуска
1. ✅ Лендинг на Netlify — готов
2. ✅ GitHub репо создан и код запушен
3. ⏳ Railway деплой — выбрать репо в UI или через API
4. ⏳ Добавить BOT_TOKEN в Railway variables
5. ⏳ Проверить бота в Telegram
6. ⏳ Начать outreach (рассылка бизнесам)

## 📧 Outreach сообщения
Готовы в `outreach_kit.md` — копипастить в Instagram Direct / WhatsApp.

## 2026-12-14: Бот задеплоен на Railway ✅
- Проект: superb-connection (6ae58653-2004-45f7-b1e4-99ab5eb0b00e)
- Сервис: sintaksis-bot, ветка main, автодеплой при пуше
- Деплой 1f94ca5e: SUCCESS, инстанс RUNNING
- BOT_TOKEN передан через переменные окружения Railway (токен убран из кода)
- Репо сделан публичным для деплоя через GitHub App

## 2026-12-14 (автопилот): Бот v2 задеплоен ✅
- Коммит 72f0785: фикс уведомления владельца (/status → OWNER_CHAT_ID из env) + команда /status
- Railway redeploy fab01e09: SUCCESS, бот обновлён
- getMe: WebFactory_robot активен

## Автономный план на пока юзер уходит:
1. ✅ Проверка живости бота (getMe ok)
2. ✅ Фикс owner-notification + /status → деплой SUCCESS
3. ⏳ Собрать 10 бизнес-контактов для outreach (поиск в сети)
4. ⏳ Финализировать outreach_messages.md с новой ценой/демо-ботом

## Итог автопилота (2026-12-14):
- ✅ Бот v2 (/status, фикс owner-notify) задеплоен: fab01e09 SUCCESS
- ✅ 9 бизнес-контактов собраны в outreach_messages.md + тактика 5/день
- ✅ portfolio.md: актуальный лендинг URL, опечатки исправлены (8582b53)
- ✅ Лендинг жив (200), контакты и цены на месте
- ⏳ Ждёт юзера: отправка outreach в Instagram Direct (ручное действие — нужен его аккаунт IG)
