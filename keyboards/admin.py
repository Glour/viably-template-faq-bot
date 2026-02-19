"""Admin keyboards"""
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton


def admin_menu():
    """Admin menu keyboard"""
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📝 Questions"), KeyboardButton(text="📁 Categories")],
            [KeyboardButton(text="📊 Statistics"), KeyboardButton(text="🔍 Search Logs")],
            [KeyboardButton(text="◀️ Back to bot")]
        ],
        resize_keyboard=True
    )


def question_management(question_id):
    """Question management keyboard"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✏️ Edit", callback_data=f"edit_q:{question_id}")],
            [InlineKeyboardButton(text="🗑 Delete", callback_data=f"del_q:{question_id}")],
            [InlineKeyboardButton(text="◀️ Back", callback_data="admin_questions")]
        ]
    )


def category_management(category_id):
    """Category management keyboard"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✏️ Edit", callback_data=f"edit_cat:{category_id}")],
            [InlineKeyboardButton(text="🗑 Delete", callback_data=f"del_cat:{category_id}")],
            [InlineKeyboardButton(text="◀️ Back", callback_data="admin_categories")]
        ]
    )
