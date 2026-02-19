"""User keyboards"""
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


def main_menu():
    """Main menu keyboard"""
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📁 Categories"), KeyboardButton(text="🔍 Search")],
            [KeyboardButton(text="⭐ Popular"), KeyboardButton(text="ℹ️ About")]
        ],
        resize_keyboard=True
    )


def categories_keyboard(categories):
    """Categories keyboard"""
    builder = InlineKeyboardBuilder()
    for category in categories:
        builder.button(
            text=f"{category.emoji} {category.name}",
            callback_data=f"cat:{category.id}"
        )
    builder.adjust(2)
    return builder.as_markup()


def questions_keyboard(questions, category_id=None):
    """Questions list keyboard"""
    builder = InlineKeyboardBuilder()
    for question in questions:
        # Truncate long questions
        q_text = question.question[:50] + "..." if len(question.question) > 50 else question.question
        builder.button(
            text=q_text,
            callback_data=f"q:{question.id}"
        )
    if category_id:
        builder.button(text="◀️ Back to categories", callback_data="categories")
    builder.adjust(1)
    return builder.as_markup()


def question_detail_keyboard(question_id, category_id):
    """Question detail keyboard"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="👍 Helpful", callback_data=f"helpful:{question_id}")],
            [InlineKeyboardButton(text="◀️ Back", callback_data=f"cat:{category_id}")]
        ]
    )


def search_results_keyboard(questions):
    """Search results keyboard"""
    builder = InlineKeyboardBuilder()
    for question in questions[:10]:  # Limit to 10 results
        q_text = question.question[:50] + "..." if len(question.question) > 50 else question.question
        builder.button(
            text=q_text,
            callback_data=f"q:{question.id}"
        )
    builder.adjust(1)
    return builder.as_markup()
