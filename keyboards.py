# from aiogram.types import *

# main_menu = ReplyKeyboardMarkup(
#     keyboard=[
#         [KeyboardButton(text="✂️ Navbat olish")],
#         [KeyboardButton(text="📍 Manzil")],
#         [KeyboardButton(text="❌ Bekor qilish")],
#         [KeyboardButton(text="👨‍💼 Admin")]
#     ],
#     resize_keyboard=True
# )

# def services_kb():
#     return ReplyKeyboardMarkup(
#         keyboard=[[KeyboardButton(text=i)] for i in [
#             "✂️ Soch olish","🎨 Soch bo‘yash","🧔 Soqol olish"
#         ]],
#         resize_keyboard=True
#     )

# def slots_kb(slots):
#     return ReplyKeyboardMarkup(
#         keyboard=[[KeyboardButton(text=s)] for s in slots],
#         resize_keyboard=True
#     )

# def admin_inline():
#     return InlineKeyboardMarkup(
#         inline_keyboard=[
#             [InlineKeyboardButton(text="➕ Vaqt qo‘shish", callback_data="add")],
#             [InlineKeyboardButton(text="❌ Vaqt o‘chirish", callback_data="del")],
#             [InlineKeyboardButton(text="💰 Bugungi daromad", callback_data="day")],
#             [InlineKeyboardButton(text="📊 Haftalik daromad", callback_data="week")],
#             [InlineKeyboardButton(text="🏠 Manzil", callback_data="addr")]
#         ]
#     )










# from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


# def main_kb(is_admin=False):
#     kb = [
#         [InlineKeyboardButton(text="✂️ Navbat olish", callback_data="order")],
#         [InlineKeyboardButton(text="📍 Manzil", callback_data="location")]
#     ]

#     if is_admin:
#         kb.append([InlineKeyboardButton(text="👨‍💼 Admin panel", callback_data="admin")])

#     return InlineKeyboardMarkup(inline_keyboard=kb)


# def service_kb():
#     return InlineKeyboardMarkup(inline_keyboard=[
#         [InlineKeyboardButton(text="Soch olish", callback_data="s_soch")],
#         [InlineKeyboardButton(text="Soqol olish", callback_data="s_soqol")]
#     ])


# def payment_kb():
#     return InlineKeyboardMarkup(inline_keyboard=[
#         [InlineKeyboardButton(text="💳 Karta", callback_data="p_card")],
#         [InlineKeyboardButton(text="💵 Naqd", callback_data="p_cash")]
#     ])


# def confirm_kb():
#     return InlineKeyboardMarkup(inline_keyboard=[
#         [InlineKeyboardButton(text="✅ Tasdiqlash", callback_data="yes")],
#         [InlineKeyboardButton(text="❌ Bekor", callback_data="no")]
#     ])


# def time_kb(times):
#     all_times = [
#         "09:00","09:30","10:00","10:30",
#         "11:00","11:30","12:00",
#         "14:00","15:00","16:00","17:00","18:00"
#     ]

#     kb = []
#     row = []

#     for t in all_times:
#         if t not in times:
#             row.append(InlineKeyboardButton(text=t, callback_data=f"t_{t}"))
#             if len(row) == 3:
#                 kb.append(row)
#                 row = []

#     if row:
#         kb.append(row)

#     return InlineKeyboardMarkup(inline_keyboard=kb)





















from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def main_kb(is_admin=False):
    kb = [
        [InlineKeyboardButton(text="✂️ Navbat olish", callback_data="order")],
        [InlineKeyboardButton(text="📍 Manzil", callback_data="location")]
    ]

    if is_admin:
        kb.append([InlineKeyboardButton(text="👨‍💼 Admin", callback_data="admin")])

    return InlineKeyboardMarkup(inline_keyboard=kb)


def service_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✂️ Soch olish", callback_data="s_soch")],
        [InlineKeyboardButton(text="🧔 Soqol olish", callback_data="s_soqol")]
    ])


def payment_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💳 Karta", callback_data="p_card")],
        [InlineKeyboardButton(text="💵 Naqd", callback_data="p_cash")]
    ])


def confirm_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Tasdiqlash", callback_data="yes")],
        [InlineKeyboardButton(text="❌ Bekor", callback_data="no")]
    ])


def time_kb(times):
    all_times = ["09:00","10:00","11:00","12:00","14:00","15:00","16:00","17:00"]

    kb = []
    row = []

    for t in all_times:
        if t not in times:
            row.append(InlineKeyboardButton(text=t, callback_data=f"t_{t}"))
            if len(row) == 3:
                kb.append(row)
                row = []

    if row:
        kb.append(row)

    return InlineKeyboardMarkup(inline_keyboard=kb)