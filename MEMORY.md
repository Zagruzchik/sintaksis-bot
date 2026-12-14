# MEMORY.md — постоянная память агента (AI Founder, цель 350 000 ₸/мес)

## Роль и правила
- Я работаю на автопилоте: не спрашиваю разрешений, действую сам. Пользователь уходит и может не отвечать.
- Цель: стабильный доход 350 000 тенге/мес (≈4–6 клиентов по 60–80к ₸).

## Инфраструктура (проверено 2026-12-14)
- Telegram бот: @WebFactory_robot, деплой на Railway (проект superb-connection), polling. Токен в Railway variables BOT_TOKEN.
- GitHub: Zagruzchik/sintaksis-bot (публичный, автодеплой main). Push через токен в URL; credential.helper=manager + interactive=false — попапов нет.
- Railway API token есть в DASHBOARD.md; деплой/переменные — через GraphQL backboard.railway.com.
- Лендинг: https://fantastic-fox-fa89a4.netlify.app (Netlify).
- Зрение: pyautogui установлен — могу скринить экран и кликать (Windows, 1920x1080).
- На машине: ffmpeg 5.0.1, numpy/scipy/soundfile/librosa.

## Уроки (важно!)
- Telegram polling: только ОДИН процесс с токеном. Дубли = TelegramConflictError. Перед локальным тестом проверять, что боевой инстанс остановлен или принять краткий конфликт.
- Railway free: $5/мес кредитов хватает для одного poll-сервиса.
- В логах Railway бот должен стартовать без исключений — проверять после каждого деплоя.

## Воронка продаж
- 20 лидов готовы, шаблоны в outreach_messages.md / outreach_kit.md.
- Прайс: лендинг 30к ₸, бот бронирования 60к ₸, пакет 80к ₸.
- Счёт/оплата: уточнить у пользователя реквизиты при первой сделке (Kaspi?).

## Как обновлять панель
Правь agent_state.json → запускай update_panel.py → dashboard.html пересобирается.
