# import asyncio
# from aiogram import *
# from aiogram.types import *
# from aiogram.filters import Command
# from aiogram.fsm.context import FSMContext

# from config import *
# from db import *
# from keyboards import *
# from states import *

# bot = Bot(TOKEN)
# dp = Dispatcher()

# def is_admin(uid): return uid == ADMIN_ID


# @dp.message(Command("start"))
# async def start(msg: Message):
#     await msg.answer("💈 Barber bot", reply_markup=main_menu)


# # NAVBAT
# @dp.message(F.text=="✂️ Navbat olish")
# async def navbat(msg: Message, state: FSMContext):
#     await state.set_state(BookingState.service)
#     await msg.answer("Xizmat tanlang", reply_markup=services_kb())


# # SERVICE
# @dp.message(BookingState.service)
# async def service(msg: Message, state: FSMContext):
#     if msg.text not in SERVICES: return
#     await state.update_data(service=msg.text)

#     slots = await get_slots()
#     free = [s for s in slots if not await is_busy(s)]

#     await state.set_state(BookingState.time)
#     await msg.answer("Vaqt tanlang", reply_markup=slots_kb(free))


# # TIME
# @dp.message(BookingState.time)
# async def time(msg: Message, state: FSMContext):
#     if await is_busy(msg.text):
#         await msg.answer("Band!")
#         return

#     data = await state.get_data()
#     service = data["service"]
#     price = SERVICES[service]

#     await add_booking((
#         msg.from_user.id,
#         msg.from_user.full_name,
#         msg.from_user.username,
#         service,
#         msg.text,
#         price,
#         __import__("datetime").datetime.now().isoformat()
#     ))

#     await msg.answer("✅ Bron qilindi", reply_markup=main_menu)

#     await bot.send_message(
#         ADMIN_ID,
#         f"""🔔 Yangi mijoz!
# 👤 {msg.from_user.full_name}
# 📞 @{msg.from_user.username}
# 🛠 {service}
# 🕒 {msg.text}"""
#     )

#     await state.clear()


# # CANCEL
# @dp.message(F.text=="❌ Bekor qilish")
# async def cancel(msg: Message):
#     booking = await get_user_booking(msg.from_user.id)
#     if not booking:
#         await msg.answer("Yo‘q")
#         return

#     await delete_booking(booking[0])
#     await msg.answer("❌ Bekor qilindi")


# # ADMIN
# @dp.message(F.text=="👨‍💼 Admin")
# async def admin(msg: Message):
#     if is_admin(msg.from_user.id):
#         await msg.answer("Admin panel", reply_markup=admin_inline())
#     else:
#         await msg.answer("Siz admin emassiz")


# # RUN
# async def main():
#     await init_db()
#     await dp.start_polling(bot)

# asyncio.run(main())


























# [4/17/2026 11:06] LAZIZBEK_GʻOIBOV: import asyncio, sqlite3, pandas as pd
# import asyncio
# from dbm import sqlite3
# from os import name

# from aiogram import Bot, Dispatcher, types, F
# from aiogram.filters import Command
# from aiogram.fsm.context import FSMContext
# from aiogram.fsm.state import State, StatesGroup
# from aiogram.types import FSInputFile, ReplyKeyboardRemove
# from config import TOKEN, ADMIN_ID, MY_CARD, CARD_NAME, LATITUDE, LONGITUDE
# import keyboards as kb

# bot = Bot(token=TOKEN)
# dp = Dispatcher()

# def init_db():
#     conn = sqlite3.connect('business.db'); cursor = conn.cursor()
#     cursor.execute('''CREATE TABLE IF NOT EXISTS stats (service_type TEXT PRIMARY KEY, queue INTEGER, cash_income INTEGER, card_income INTEGER, clients_count INTEGER)''')
#     cursor.execute('CREATE TABLE IF NOT EXISTS booked_times (time_val TEXT PRIMARY KEY)')
#     cursor.execute('''CREATE TABLE IF NOT EXISTS clients_list (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, phone TEXT, service TEXT, time TEXT, queue_num INTEGER, payment_type TEXT, category TEXT)''')
#     cursor.execute("INSERT OR IGNORE INTO stats VALUES ('Sartaroshxona', 0, 0, 0, 0)")
#     cursor.execute("INSERT OR IGNORE INTO stats VALUES ('Shifoxona', 0, 0, 0, 0)")
#     conn.commit(); conn.close()

# class AppState(StatesGroup):
#     waiting_for_phone = State(); waiting_for_payment = State(); waiting_for_check = State(); waiting_for_confirm = State()

# async def get_confirmation_text(state: FSMContext, full_name: str):
#     data = await state.get_data()
#     return (f"📋 <b>Ma'lumotlarni tekshiring:</b>\n\n👤 <b>Mijoz:</b> {full_name}\n📞 <b>Tel:</b> {data.get('phone')}\n"
#             f"🛠 <b>Xizmat:</b> {data.get('service')}\n🕒 <b>Vaqt:</b> {data.get('time')}\n💰 <b>Narxi:</b> 40,000 so'm\n"
#             f"💳 <b>To'lov:</b> {data.get('payment_type')}\n\n<b>Tasdiqlaysizmi?</b>")

# @dp.message(Command("start"))
# async def cmd_start(message: types.Message):
#     init_db(); is_admin = (message.from_user.id == ADMIN_ID)
#     await message.answer(f"Assalomu alaykum, {message.from_user.first_name}!\nBo'limni tanlang:", reply_markup=kb.main_menu(is_admin))

# @dp.message(F.text == "Sartaroshxona")
# async def barber(message: types.Message): await message.answer("✂️ Xizmatni tanlang:", reply_markup=kb.barber_services())
# @dp.message(F.text == "Shifoxona")
# async def clinic(message: types.Message): await message.answer("🏥 Xizmatni tanlang:", reply_markup=kb.clinic_services())

# @dp.message(F.text.in_(["Soch olish", "Soqol olish", "Terapevt", "Stomatolog", "Uzi"]))
# async def service_select(message: types.Message, state: FSMContext):
#     await state.update_data(service=message.text)
#     conn = sqlite3.connect('business.db'); booked = [row[0] for row in conn.execute("SELECT time_val FROM booked_times").fetchall()]; conn.close()
#     await message.answer("🕒 Vaqtni tanlang:", reply_markup=kb.time_slots(booked))

# @dp.callback_query(F.data.startswith("time_"))
# async def time_select(callback: types.CallbackQuery, state: FSMContext):
#     await state.update_data(time=callback.data.replace("time_", ""))
#     curr = await state.get_state()
#     if curr == AppState.waiting_for_confirm:
#         await callback.message.edit_text(await get_confirmation_text(state, callback.from_user.full_name), reply_markup=kb.confirm_keyboard(), parse_mode="HTML")
#     else:
#         await callback.message.answer("📱 Telefon raqamingizni yuboring:", reply_markup=kb.phone_number_keyboard()); await state.set_state(AppState.waiting_for_phone)
#     await callback.answer()

# @dp.message(AppState.waiting_for_phone, F.contact)
# async def phone_received(message: types.Message, state: FSMContext):
#     await state.update_data(phone=message.contact.phone_number); await message.answer("✅ Qabul qilindi.", reply_markup=ReplyKeyboardRemove())
#     await message.answer("💰 To'lov turi:", reply_markup=kb.payment_method_keyboard()); await state.set_state(AppState.waiting_for_payment)
# [4/17/2026 11:06] LAZIZBEK_GʻOIBOV: @dp.callback_query(AppState.waiting_for_payment, F.data == "pay_now")
# async def pay_now(callback: types.CallbackQuery, state: FSMContext):
#     await state.update_data(payment_type="💳 Karta"); await callback.message.edit_text(f"💳 Karta: <code>{MY_CARD}</code>\n💰 40,000 so'm\n\nChekni yuboring!", parse_mode="HTML"); await state.set_state(AppState.waiting_for_check)

# @dp.callback_query(AppState.waiting_for_payment, F.data == "pay_later")
# async def pay_later(callback: types.CallbackQuery, state: FSMContext):
#     await state.update_data(payment_type="💵 Naqd"); await callback.message.edit_text(await get_confirmation_text(state, callback.from_user.full_name), reply_markup=kb.confirm_keyboard(), parse_mode="HTML"); await state.set_state(AppState.waiting_for_confirm)

# @dp.message(AppState.waiting_for_check, F.photo)
# async def check_received(message: types.Message, state: FSMContext):
#     await state.update_data(check_photo=message.photo[-1].file_id); await message.answer(await get_confirmation_text(state, message.from_user.full_name), reply_markup=kb.confirm_keyboard(), parse_mode="HTML"); await state.set_state(AppState.waiting_for_confirm)

# # --- TAHRIRLASH ---
# @dp.callback_query(AppState.waiting_for_confirm, F.data == "confirm_edit")
# async def proc_edit(c: types.CallbackQuery): await c.message.edit_text("✏️ Nimani o'zgartiramiz?", reply_markup=kb.edit_menu())

# @dp.callback_query(F.data == "edit_service")
# async def e_ser(c: types.CallbackQuery, s: FSMContext): await c.message.delete(); await c.message.answer("🛠 Bo'lim:", reply_markup=kb.main_menu()); await s.set_state(None)
# @dp.callback_query(F.data == "edit_time")
# async def e_tim(c: types.CallbackQuery, s: FSMContext):
#     conn = sqlite3.connect('business.db'); booked = [row[0] for row in conn.execute("SELECT time_val FROM booked_times").fetchall()]; conn.close()
#     await c.message.edit_text("🕒 Yangi vaqt:", reply_markup=kb.time_slots(booked))
# @dp.callback_query(F.data == "edit_phone")
# async def e_pho(c: types.CallbackQuery, s: FSMContext): await c.message.delete(); await c.message.answer("📱 Telefon:", reply_markup=kb.phone_number_keyboard()); await s.set_state(AppState.waiting_for_phone)
# @dp.callback_query(F.data == "edit_payment")
# async def e_pay(c: types.CallbackQuery, s: FSMContext): await c.message.edit_text("💳 To'lov:", reply_markup=kb.payment_method_keyboard()); await s.set_state(AppState.waiting_for_payment)
# @dp.callback_query(F.data == "confirm_back")
# async def e_bac(c: types.CallbackQuery, s: FSMContext): await c.message.edit_text(await get_confirmation_text(s, c.from_user.full_name), reply_markup=kb.confirm_keyboard(), parse_mode="HTML")

# # --- TASDIQLASH (DIZAYN) ---
# @dp.callback_query(AppState.waiting_for_confirm, F.data == "confirm_yes")
# async def process_confirm(callback: types.CallbackQuery, state: FSMContext):
#     data = await state.get_data(); category = "Shifoxona" if data['service'] in ["Terapevt", "Stomatolog", "Uzi"] else "Sartaroshxona"
#     income = "card_income" if "Karta" in data['payment_type'] else "cash_income"
#     conn = sqlite3.connect('business.db'); cursor = conn.cursor()
#     cursor.execute(f"UPDATE stats SET queue = queue + 1, {income} = {income} + 40, clients_count = clients_count + 1 WHERE service_type = ?", (category,))
#     cursor.execute("SELECT queue FROM stats WHERE service_type = ?", (category,)); q = cursor.fetchone()[0]
#     cursor.execute("INSERT INTO clients_list (name, phone, service, time, queue_num, payment_type, category) VALUES (?,?,?,?,?,?,?)", (callback.from_user.full_name, data['phone'], data['service'], data['time'], q, data['payment_type'], category))
#     cursor.execute("INSERT INTO booked_times (time_val) VALUES (?)", (data['time'],)); conn.commit(); conn.close()
# [4/17/2026 11:06] LAZIZBEK_GʻOIBOV: await callback.message.delete()
#     res = (f"🌟 <b>MUVAFFAQIYATLI BAND QILINDI!</b> 🌟\n━━━━━━━━━━━━━━━\n👤 <b>Mijoz:</b> <code>{callback.from_user.full_name}</code>\n"
#            f"🛠 <b>Xizmat:</b> <code>{data['service']}</code>\n🕒 <b>Vaqt:</b> <code>{data['time']}</code>\n💰 <b>Narxi:</b> <code>40,000 so'm</code>\n"
#            f"💳 <b>To'lov:</b> <code>{data['payment_type']}</code>\n━━━━━━━━━━━━━━━\n🔢 <b>NAVIBAT:</b> 🔥 <b>{q}</b> 🔥\n━━━━━━━━━━━━━━━\n📍 <i>O'z vaqtida keling!</i>")
#     await callback.message.answer(res, parse_mode="HTML", reply_markup=kb.main_menu(callback.from_user.id == ADMIN_ID))
    
#     msg = f"🔔 <b>YANGI MIJOZ!</b>\n👤 {callback.from_user.full_name}\n📞 {data['phone']}\n🛠 {data['service']}\n🕒 {data['time']}\n🔢 Navbat: {q}"
#     if 'check_photo' in data: await bot.send_photo(ADMIN_ID, data['check_photo'], caption=msg, parse_mode="HTML")
#     else: await bot.send_message(ADMIN_ID, msg, parse_mode="HTML")
#     await state.clear()

# @dp.callback_query(AppState.waiting_for_confirm, F.data == "confirm_no")
# async def p_can(c: types.CallbackQuery, s: FSMContext): await s.clear(); await c.message.delete(); await c.message.answer("❌ Bekor qilindi.", reply_markup=kb.main_menu(c.from_user.id == ADMIN_ID))

# @dp.message(F.text == "📊 Statistika")
# async def stats_view(m: types.Message):
#     if m.from_user.id == ADMIN_ID:
#         conn = sqlite3.connect('business.db'); s = conn.execute("SELECT queue, cash_income, card_income, clients_count FROM stats WHERE service_type = 'Sartaroshxona'").fetchone(); h = conn.execute("SELECT queue, cash_income, card_income, clients_count FROM stats WHERE service_type = 'Shifoxona'").fetchone(); conn.close()
#         await m.answer(f"📊 <b>STATISTIKA</b>\n\n✂️ Sartaroshxona: {s[3]} mijoz, {s[1]+s[2]},000 so'm\n🏥 Shifoxona: {h[3]} mijoz, {h[1]+h[2]},000 so'm", parse_mode="HTML")

# @dp.message(F.text == "📁 Excel yuklab olish")
# async def excel_view(m: types.Message):
#     if m.from_user.id == ADMIN_ID:
#         conn = sqlite3.connect('business.db'); df = pd.read_sql_query("SELECT * FROM clients_list", conn); conn.close(); df.to_excel("hisobot.xlsx", index=False)
#         await m.answer_document(FSInputFile("hisobot.xlsx"))

# @dp.message(F.text == "🏠 Bosh menyu")
# async def back_home(m: types.Message): await cmd_start(m)
# @dp.message(F.text == "📍 Adres")
# async def addr(m: types.Message): await m.answer_location(latitude=LATITUDE, longitude=LONGITUDE)

# async def main(): init_db(); await dp.start_polling(bot)
# if name == "main": asyncio.run(main())






# import asyncio
# from aiogram import Bot, Dispatcher, types, F
# from aiogram.filters import Command
# from aiogram.fsm.context import FSMContext
# from aiogram.fsm.state import State, StatesGroup

# import config as cfg
# import keyboards as kb
# import db

# TOKEN = "8666289877:AAHvNXB1mGM24Q9CRFqrk-TL3JCBUnkNdag"
# bot = Bot(TOKEN)
# dp = Dispatcher()


# # ================= STATES =================
# class Order(StatesGroup):
#     service = State()
#     time = State()
#     phone = State()
#     payment = State()
#     confirm = State()


# # ================= START =================
# @dp.message(Command("start"))
# async def start(m: types.Message):
#     db.init_db()

#     await m.answer(
#         "✂️ Barber Bot\nBuyurtma bering:",
#         reply_markup=kb.main_kb(m.from_user.id == cfg.ADMIN_ID)
#     )


# # ================= ORDER =================
# @dp.callback_query(F.data == "order")
# async def order(c: types.CallbackQuery):
#     await c.message.edit_text("✂️ Xizmatni tanlang:", reply_markup=kb.service_kb())
#     await c.answer()


# # ================= SERVICE =================
# @dp.callback_query(F.data.startswith("s_"))
# async def service(c: types.CallbackQuery, state: FSMContext):

#     service = c.data.split("_")[1]

#     await state.update_data(
#         service=service,
#         user_id=c.from_user.id,
#         name=c.from_user.full_name
#     )

#     booked = db.get_booked_times()

#     await c.message.edit_text(
#         "🕐 Vaqt tanlang:",
#         reply_markup=kb.time_kb(booked)
#     )


# # ================= TIME =================
# @dp.callback_query(F.data.startswith("t_"))
# async def time(c: types.CallbackQuery, state: FSMContext):

#     time = c.data.replace("t_", "")
#     await state.update_data(time=time)

#     await c.message.edit_text("📱 Telefon raqam yozing:")
#     await state.set_state(Order.phone)


# # ================= PHONE =================
# @dp.message(Order.phone)
# async def phone(m: types.Message, state: FSMContext):

#     await state.update_data(phone=m.text)

#     await m.answer("💳 To‘lov:", reply_markup=kb.payment_kb())
#     await state.set_state(Order.payment)


# # ================= PAYMENT =================
# @dp.callback_query(Order.payment, F.data == "p_card")
# async def card(c: types.CallbackQuery, state: FSMContext):
#     await state.update_data(payment="card")
#     await confirm(c.message, state)
#     await state.set_state(Order.confirm)


# @dp.callback_query(Order.payment, F.data == "p_cash")
# async def cash(c: types.CallbackQuery, state: FSMContext):
#     await state.update_data(payment="cash")
#     await confirm(c.message, state)
#     await state.set_state(Order.confirm)


# # ================= CONFIRM =================
# async def confirm(msg, state):
#     d = await state.get_data()

#     text = f"""
# 👤 {d['name']}
# 📞 {d['phone']}
# ✂️ {d['service']}
# 🕐 {d['time']}
# 💳 {d['payment']}

# Tasdiqlaysizmi?
# """

#     await msg.answer(text, reply_markup=kb.confirm_kb())


# # ================= FINAL =================
# @dp.callback_query(Order.confirm, F.data == "yes")
# async def yes(c: types.CallbackQuery, state: FSMContext):

#     data = await state.get_data()

#     queue = db.get_queue() + 1
#     db.save_booking(data, queue)

#     await c.message.answer(
#         f"✅ Tasdiqlandi\n🔢 Navbat: {queue}",
#         reply_markup=kb.main_kb(c.from_user.id == cfg.ADMIN_ID)
#     )

#     await bot.send_message(
#         cfg.ADMIN_ID,
#         f"🚨 NEW\n{data['name']}\n{data['phone']}\n{data['service']}\n{data['time']}"
#     )

#     await state.clear()


# @dp.callback_query(Order.confirm, F.data == "no")
# async def no(c: types.CallbackQuery, state: FSMContext):
#     await state.clear()
#     await c.message.answer("❌ Bekor qilindi", reply_markup=kb.main_kb())


# # ================= LOCATION =================
# @dp.callback_query(F.data == "location")
# async def location(c: types.CallbackQuery):
#     await c.message.answer_location(cfg.LATITUDE, cfg.LONGITUDE)


# # ================= ADMIN =================
# @dp.callback_query(F.data == "admin")
# async def admin(c: types.CallbackQuery):

#     if c.from_user.id != cfg.ADMIN_ID:
#         return

#     q, clients = db.get_stats()

#     await c.message.answer(
#         f"👨‍💼 ADMIN\n\nQueue: {q}\nClients: {clients}"
#     )


# # ================= RUN =================
# async def main():
#     db.init_db()
#     await dp.start_polling(bot)


# if __name__ == "__main__":
#     asyncio.run(main())





























import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

import config as cfg
import keyboards as kb
import db

bot = Bot(cfg.TOKEN)
dp = Dispatcher()


class Order(StatesGroup):
    phone = State()
    payment = State()
    confirm = State()


@dp.message(Command("start"))
async def start(m: types.Message):
    db.init_db()
    await m.answer("✂️ Barber Bot", reply_markup=kb.main_kb(m.from_user.id == cfg.ADMIN_ID))


@dp.callback_query(F.data == "order")
async def order(c: types.CallbackQuery, state: FSMContext):
    await state.clear()
    await c.message.edit_text("🛠 Xizmat tanlang:", reply_markup=kb.service_kb())


@dp.callback_query(F.data.startswith("s_"))
async def service(c: types.CallbackQuery, state: FSMContext):
    await state.update_data(
        service=c.data.split("_")[1],
        user_id=c.from_user.id,
        name=c.from_user.full_name
    )

    times = db.get_booked_times()

    await c.message.edit_text("🕐 Vaqt:", reply_markup=kb.time_kb(times))


@dp.callback_query(F.data.startswith("t_"))
async def time(c: types.CallbackQuery, state: FSMContext):
    await state.update_data(time=c.data.replace("t_", ""))
    await c.message.edit_text("📱 Telefon kiriting:")
    await state.set_state(Order.phone)


@dp.message(Order.phone)
async def phone(m: types.Message, state: FSMContext):
    await state.update_data(phone=m.text)
    await m.answer("💳 To‘lov:", reply_markup=kb.payment_kb())
    await state.set_state(Order.payment)


@dp.callback_query(Order.payment)
async def payment(c: types.CallbackQuery, state: FSMContext):
    await state.update_data(payment=c.data.replace("p_", ""))
    data = await state.get_data()

    text = f"""
👤 {data['name']}
📞 {data['phone']}
✂️ {data['service']}
🕐 {data['time']}
💳 {data['payment']}

Tasdiqlaysizmi?
"""
    await c.message.answer(text, reply_markup=kb.confirm_kb())
    await state.set_state(Order.confirm)


@dp.callback_query(Order.confirm, F.data == "yes")
async def confirm_yes(c: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()

    queue = db.get_queue() + 1
    db.save_booking(data, queue)

    await c.message.answer(f"✅ Band qilindi\n🔢 Navbat: {queue}",
                           reply_markup=kb.main_kb(c.from_user.id == cfg.ADMIN_ID))

    await bot.send_message(cfg.ADMIN_ID,
                           f"🆕 Mijoz\n{data['name']}\n{data['phone']}\n{data['service']} {data['time']}")

    await state.clear()


@dp.callback_query(Order.confirm, F.data == "no")
async def confirm_no(c: types.CallbackQuery, state: FSMContext):
    await state.clear()
    await c.message.answer("❌ Bekor qilindi", reply_markup=kb.main_kb())


@dp.callback_query(F.data == "location")
async def location(c: types.CallbackQuery):
    await c.message.answer_location(cfg.LATITUDE, cfg.LONGITUDE)


@dp.callback_query(F.data == "admin")
async def admin(c: types.CallbackQuery):
    if c.from_user.id != cfg.ADMIN_ID:
        return

    q, clients = db.get_stats()

    await c.message.answer(f"👨‍💼 Admin\nQueue: {q}\nClients: {clients}")


async def main():
    db.init_db()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())