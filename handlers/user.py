"""User handlers"""
from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from sqlalchemy import select

from database.db import SessionLocal, User, Category, Question
from keyboards.user import main_menu, categories_keyboard, questions_keyboard, question_detail_keyboard
from config import BOT_NAME, WELCOME_MESSAGE

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    """Start command handler"""
    async with SessionLocal() as session:
        # Add user to database
        user = await session.get(User, message.from_user.id)
        if not user:
            user = User(
                id=message.from_user.id,
                username=message.from_user.username,
                first_name=message.from_user.first_name
            )
            session.add(user)
            await session.commit()
    
    await message.answer(
        f"👋 <b>{WELCOME_MESSAGE}</b>\n\n"
        f"I'm {BOT_NAME}, your knowledge base assistant!\n\n"
        "🔍 You can search by typing your question\n"
        "📁 Or browse categories using the menu below\n"
        "⭐ Check popular questions for quick answers",
        reply_markup=main_menu()
    )


@router.message(F.text == "📁 Categories")
@router.callback_query(F.data == "categories")
async def show_categories(event: Message | CallbackQuery):
    """Show all categories"""
    async with SessionLocal() as session:
        result = await session.execute(
            select(Category).where(Category.is_active == True).order_by(Category.order)
        )
        categories = result.scalars().all()
    
    if not categories:
        text = "❌ No categories available yet."
        if isinstance(event, Message):
            await event.answer(text)
        else:
            await event.message.edit_text(text)
            await event.answer()
        return
    
    text = "📁 <b>Choose a category:</b>"
    keyboard = categories_keyboard(categories)
    
    if isinstance(event, Message):
        await event.answer(text, reply_markup=keyboard)
    else:
        await event.message.edit_text(text, reply_markup=keyboard)
        await event.answer()


@router.callback_query(F.data.startswith("cat:"))
async def show_category_questions(callback: CallbackQuery):
    """Show questions in category"""
    category_id = int(callback.data.split(":")[1])
    
    async with SessionLocal() as session:
        category = await session.get(Category, category_id)
        if not category:
            await callback.answer("Category not found", show_alert=True)
            return
        
        result = await session.execute(
            select(Question).where(
                Question.category_id == category_id,
                Question.is_active == True
            ).order_by(Question.views.desc())
        )
        questions = result.scalars().all()
    
    if not questions:
        await callback.answer("No questions in this category yet", show_alert=True)
        return
    
    text = (
        f"{category.emoji} <b>{category.name}</b>\n\n"
        f"{category.description or ''}\n\n"
        f"Select a question:"
    )
    
    await callback.message.edit_text(
        text,
        reply_markup=questions_keyboard(questions, category_id)
    )
    await callback.answer()


@router.callback_query(F.data.startswith("q:"))
async def show_question(callback: CallbackQuery):
    """Show question answer"""
    question_id = int(callback.data.split(":")[1])
    
    async with SessionLocal() as session:
        question = await session.get(Question, question_id)
        if not question or not question.is_active:
            await callback.answer("Question not found", show_alert=True)
            return
        
        # Increment views
        question.views += 1
        await session.commit()
        
        category = await session.get(Category, question.category_id)
    
    text = (
        f"❓ <b>{question.question}</b>\n\n"
        f"✅ {question.answer}\n\n"
        f"👁 Views: {question.views}"
    )
    
    await callback.message.edit_text(
        text,
        reply_markup=question_detail_keyboard(question_id, category.id)
    )
    await callback.answer()


@router.callback_query(F.data.startswith("helpful:"))
async def mark_helpful(callback: CallbackQuery):
    """Mark answer as helpful"""
    await callback.answer("👍 Thank you for your feedback!", show_alert=False)


@router.message(F.text == "⭐ Popular")
async def show_popular(message: Message):
    """Show popular questions"""
    async with SessionLocal() as session:
        result = await session.execute(
            select(Question).where(
                Question.is_active == True
            ).order_by(Question.views.desc()).limit(10)
        )
        questions = result.scalars().all()
    
    if not questions:
        await message.answer("❌ No questions available yet.")
        return
    
    text = "⭐ <b>Popular Questions:</b>\n\n"
    for i, q in enumerate(questions, 1):
        text += f"{i}. {q.question} (👁 {q.views})\n"
    
    await message.answer(text, reply_markup=questions_keyboard(questions))


@router.message(F.text == "ℹ️ About")
async def show_about(message: Message):
    """Show bot info"""
    await message.answer(
        f"ℹ️ <b>About {BOT_NAME}</b>\n\n"
        "This is an FAQ bot built with Viably template.\n\n"
        "🔍 Search for answers by typing your question\n"
        "📁 Browse categories for organized topics\n"
        "⭐ Check popular questions\n\n"
        "Created with ❤️ using Viably Template Generator"
    )
