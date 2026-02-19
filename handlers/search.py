"""Search handlers"""
from aiogram import Router, F
from aiogram.types import Message
from sqlalchemy import select, or_

from database.db import SessionLocal, Question, SearchLog
from keyboards.user import search_results_keyboard

router = Router()


@router.message(F.text == "🔍 Search")
async def search_prompt(message: Message):
    """Prompt user to search"""
    await message.answer(
        "🔍 <b>Search</b>\n\n"
        "Type your question or keywords to search in our knowledge base.\n\n"
        "Example: <i>How to reset password?</i>"
    )


@router.message(F.text & ~F.text.startswith("/") & ~F.text.in_(["📁 Categories", "🔍 Search", "⭐ Popular", "ℹ️ About"]))
async def search_questions(message: Message):
    """Search for questions by keywords"""
    query = message.text.strip().lower()
    
    if len(query) < 3:
        await message.answer("❌ Search query too short. Please enter at least 3 characters.")
        return
    
    async with SessionLocal() as session:
        # Search in question, answer, and keywords
        search_filter = or_(
            Question.question.ilike(f"%{query}%"),
            Question.answer.ilike(f"%{query}%"),
            Question.keywords.ilike(f"%{query}%")
        )
        
        result = await session.execute(
            select(Question).where(
                Question.is_active == True,
                search_filter
            ).order_by(Question.views.desc()).limit(10)
        )
        questions = result.scalars().all()
        
        # Log search
        search_log = SearchLog(
            user_id=message.from_user.id,
            query=query,
            found=len(questions) > 0
        )
        session.add(search_log)
        await session.commit()
    
    if not questions:
        await message.answer(
            f"❌ No results found for: <i>{message.text}</i>\n\n"
            "Try different keywords or browse categories.",
            parse_mode="HTML"
        )
        return
    
    text = f"🔍 <b>Search Results</b> ({len(questions)} found):\n\n"
    text += f"Query: <i>{message.text}</i>\n\n"
    text += "Select a question to view the answer:"
    
    await message.answer(text, reply_markup=search_results_keyboard(questions))
