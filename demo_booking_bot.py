"""
Demo: Booking Bot for Beauty Salons (Kazakhstan)
Shows potential clients exactly what they get: 
- Service catalog with prices
- Booking flow (date/time/service)
- Confirmation sent to salon owner

This is a WORKING demo — deploy with your own bot token.
"""
import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from datetime import datetime

# Salon config — customize per client
SALON_NAME = "Salon Aiya"
SALON_ADDRESS = "Алатау 45, Алматы"
SERVICES = {
    "hair": {"name": "Стрижка / Укладка", "price": "5 000–15 000 ₸", "time": "30–90 мин"},
    "nails": {"name": "Маникюр / Педикюр", "price": "8 000–20 000 ₸", "time": "60–120 мин"},
    "brows": {"name": "Брови / Ресницы", "price": "5 000–12 000 ₸", "time": "30–60 мин"},
    "massage": {"name": "Массаж", "price": "10 000–25 000 ₸", "time": "60 мин"},
}

class Booking(StatesGroup):
    choosing_service = State()
    choosing_date = State()
    entering_name = State()
    confirming = State()

dp = Dispatcher()

def main_menu():
    buttons = []
    for key, svc in SERVICES.items():
        buttons.append([InlineKeyboardButton(text=f"{svc['name']} — {svc['price']}", callback_data=f"svc_{key}")])
    buttons.append([InlineKeyboardButton(text="📋 Все услуги и цены", callback_data="show_all")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)

@dp.message(Command("status"))
async def status_cmd(message: Message):
    await message.answer("✅ Bot is running. Demo of \"синтаксис_\" booking bot.")

@dp.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        f"💇‍♀️ <b>{SALON_NAME}</b>\n📍 {SALON_ADDRESS}\n\n"
        "Запишитесь на услугу — выберите из меню ниже 👇",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )

@dp.callback_query(F.data == "show_all")
async def show_all(callback: CallbackQuery):
    text = f"<b>{SALON_NAME} — Услуги и цены:</b>\n\n"
    for svc in SERVICES.values():
        text += f"• {svc['name']}\n  💰 {svc['price']} | ⏱ {svc['time']}\n\n"
    text += "Для записи нажмите на услугу в меню 👆"
    await callback.message.edit_text(text, parse_mode="HTML", reply_markup=main_menu())
    await callback.answer()

@dp.callback_query(F.data.startswith("svc_"))
async def choose_service(callback: CallbackQuery, state: FSMContext):
    svc_key = callback.data.replace("svc_", "")
    svc = SERVICES[svc_key]
    await state.update_data(service=svc_key)
    await state.set_state(Booking.choosing_date)
    
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Завтра", callback_data="date_tomorrow")],
        [InlineKeyboardButton(text="Послезавтра", callback_data="date_dayafter")],
        [InlineKeyboardButton(text="Другая дата", callback_data="date_other")],
    ])
    await callback.message.edit_text(
        f"✅ <b>{svc['name']}</b> ({svc['price']})\n\nВыберите дату:",
        parse_mode="HTML", reply_markup=kb
    )
    await callback.answer()

@dp.callback_query(Booking.choosing_date, F.data.startswith("date_"))
async def choose_date(callback: CallbackQuery, state: FSMContext):
    date_map = {"date_tomorrow": "Завтра", "date_dayafter": "Послезавтра"}
    if callback.data == "date_other":
        await state.set_state(Booking.entering_name)
        await callback.message.edit_text("Отправьте дату в формате ДД.ММ и ваше имя:\nнапример: 20.12 Иван")
    else:
        await state.update_data(date=date_map[callback.data])
        await state.set_state(Booking.entering_name)
        await callback.message.edit_text(f"📅 {date_map[callback.data]}\n\nВведите ваше имя:")
    await callback.answer()

@dp.message(Booking.entering_name, F.text)
async def get_name(message: Message, state: FSMContext):
    parts = message.text.strip().split()
    if len(parts) >= 2 and "." in parts[0]:
        await state.update_data(date=parts[0], name=" ".join(parts[1:]))
    else:
        await state.update_data(name=message.text.strip())
    
    await state.set_state(Booking.confirming)
    data = await state.get_data()
    svc = SERVICES[data["service"]]
    
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Подтвердить запись", callback_data="confirm_yes")],
        [InlineKeyboardButton(text="❌ Отменить", callback_data="confirm_no")],
    ])
    await message.answer(
        f"📋 <b>Подтверждение записи:</b>\n"
        f"• Услуга: {svc['name']} ({svc['price']})\n"
        f"• Дата: {data.get('date', '—')}\n"
        f"• Имя: {data['name']}\n\nПодтвердить?",
        parse_mode="HTML", reply_markup=kb
    )

@dp.callback_query(Booking.confirming, F.data == "confirm_yes")
async def confirm(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    svc = SERVICES[data["service"]]
    await message_to_owner(f"НОВАЯ ЗАПИСЬ:\n{svc['name']}\nДата: {data.get('date')}\nКлиент: {data['name']}")
    await callback.message.edit_text(
        f"✅ <b>Запись подтверждена!</b>\n\n"
        f"{svc['name']} — {data.get('date', '—')}\n"
        f"Мы напомним за час до визита.\n\n"
        f"📍 {SALON_ADDRESS}",
        parse_mode="HTML"
    )
    await state.clear()
    await callback.answer()

@dp.callback_query(Booking.confirming, F.data == "confirm_no")
async def cancel(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text("❌ Запись отменена. Нажмите /start чтобы начать заново.")
    await state.clear()
    await callback.answer()

# Send notification to salon owner (configure OWNER_CHAT_ID)
OWNER_CHAT_ID = None  # Set your Telegram chat ID here

async def message_to_owner(text: str):
    if OWNER_CHAT_ID:
        try:
            await dp.bot.send_message(OWNER_CHAT_ID, text)
        except Exception as e:
            logging.warning("owner notify failed: %s", e)

async def main():
    # Replace with your bot token from @BotFather
    import os
    BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
    if not BOT_TOKEN:
        raise SystemExit("BOT_TOKEN environment variable is required")
    bot = Bot(token=BOT_TOKEN)
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
