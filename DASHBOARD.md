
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
