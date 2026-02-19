"""Admin handlers"""
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from sqlalchemy import select, func, delete

from database.db import SessionLocal, Question, Category, SearchLog
from keyboards.admin import admin_menu, question_management
from config import ADMIN_IDS

router = Router()


def is_admin(user_id: int) -> bool:
    """Check if user is admin"""
    return user_id in ADMIN_IDS


@router.message(Command("admin"))
async def cmd_admin(message: Message):
    """Admin panel"""
    if not is_admin(message.from_user.id):
        await message.answer("❌ Access denied")
        return
    
    await message.answer(
        "🔐 <b>Admin Panel</b>\n\n"
        "Manage your FAQ bot:",
        reply_markup=admin_menu()
    )


@router.message(F.text == "📝 Questions")
async def show_admin_questions(message: Message):
    """Show all questions for management"""
    if not is_admin(message.from_user.id):
        return
    
    async with SessionLocal() as session:
        result = await session.execute(
            select(Question).order_by(Question.created_at.desc()).limit(20)
        )
        questions = result.scalars().all()
    
    if not questions:
        await message.answer("📝 No questions yet.")
        return
    
    for question in questions:
        status = "✅" if question.is_active else "❌"
        text = (
            f"{status} <b>ID: {question.id}</b>\n"
            f"❓ {question.question}\n"
            f"✅ {question.answer[:100]}...\n"
            f"👁 Views: {question.views}"
        )
        await message.answer(text, reply_markup=question_management(question.id))


@router.callback_query(F.data.startswith("del_q:"))
async def delete_question(callback: CallbackQuery):
    """Delete question"""
    if not is_admin(callback.from_user.id):
        await callback.answer("Access denied", show_alert=True)
        return
    
    question_id = int(callback.data.split(":")[1])
    
    async with SessionLocal() as session:
        await session.execute(
            delete(Question).where(Question.id == question_id)
        )
        await session.commit()
    
    await callback.message.edit_text(f"🗑 Question #{question_id} deleted")
    await callback.answer()


@router.message(F.text == "📊 Statistics")
async def show_statistics(message: Message):
    """Show bot statistics"""
    if not is_admin(message.from_user.id):
        return
    
    async with SessionLocal() as session:
        # Total questions
        total_questions = await session.scalar(select(func.count(Question.id)))
        active_questions = await session.scalar(
            select(func.count(Question.id)).where(Question.is_active == True)
        )
        
        # Total categories
        total_categories = await session.scalar(select(func.count(Category.id)))
        
        # Total views
        total_views = await session.scalar(select(func.sum(Question.views))) or 0
        
        # Total searches
        total_searches = await session.scalar(select(func.count(SearchLog.id)))
        successful_searches = await session.scalar(
            select(func.count(SearchLog.id)).where(SearchLog.found == True)
        )
        
        # Most popular question
        result = await session.execute(
            select(Question).order_by(Question.views.desc()).limit(1)
        )
        top_question = result.scalar_one_or_none()
    
    success_rate = (successful_searches / total_searches * 100) if total_searches > 0 else 0
    
    text = (
        "📊 <b>FAQ Bot Statistics</b>\n\n"
        f"📝 Questions: {active_questions}/{total_questions} active\n"
        f"📁 Categories: {total_categories}\n"
        f"👁 Total Views: {total_views}\n"
        f"🔍 Total Searches: {total_searches}\n"
        f"✅ Search Success Rate: {success_rate:.1f}%\n\n"
    )
    
    if top_question:
        text += (
            f"⭐ <b>Most Popular:</b>\n"
            f"{top_question.question}\n"
            f"👁 {top_question.views} views"
        )
    
    await message.answer(text)


@router.message(F.text == "🔍 Search Logs")
async def show_search_logs(message: Message):
    """Show recent search logs"""
    if not is_admin(message.from_user.id):
        return
    
    async with SessionLocal() as session:
        result = await session.execute(
            select(SearchLog).order_by(SearchLog.created_at.desc()).limit(20)
        )
        logs = result.scalars().all()
    
    if not logs:
        await message.answer("🔍 No search logs yet.")
        return
    
    text = "🔍 <b>Recent Searches:</b>\n\n"
    
    for log in logs:
        status = "✅" if log.found else "❌"
        text += f"{status} {log.query} ({log.created_at.strftime('%Y-%m-%d %H:%M')})\n"
    
    await message.answer(text)


@router.message(F.text == "◀️ Back to bot")
async def back_to_bot(message: Message):
    """Return to user mode"""
    from keyboards.user import main_menu
    await message.answer("👤 User mode", reply_markup=main_menu())
