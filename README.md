# ❓ FAQ Bot - Telegram Knowledge Base Bot

A complete FAQ/knowledge base bot built with **aiogram 3.x** and **SQLAlchemy**. Perfect for customer support, documentation, or any Q&A system!

## ✨ Features

- 📁 **Categorized Questions** - Organize Q&A by topics
- 🔍 **Smart Search** - Search by keywords across questions and answers
- ⭐ **Popular Questions** - Track views and show trending Q&A
- 📊 **Analytics** - Search logs and statistics
- 🔐 **Admin Panel** - Manage questions and categories
- 💾 **Database** - SQLite (dev) / PostgreSQL (prod)

## 🚀 Quick Start

### Local Development

1. **Clone the repository:**
```bash
git clone https://github.com/magnetapp/viably-template-faq-bot.git
cd viably-template-faq-bot
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Configure environment:**
```bash
cp .env.example .env
# Edit .env and add your BOT_TOKEN and ADMIN_IDS
```

4. **Run the bot:**
```bash
python bot.py
```

## 📦 Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `BOT_TOKEN` | ✅ | Telegram Bot Token from [@BotFather](https://t.me/BotFather) |
| `ADMIN_IDS` | ✅ | Comma-separated admin user IDs |
| `DATABASE_URL` | ⚠️ | Database URL (default: `sqlite:///faq.db`) |
| `BOT_NAME` | ❌ | Bot name (default: "FAQ Bot") |
| `WELCOME_MESSAGE` | ❌ | Welcome text |

## 🐳 Docker Deployment

### Using Docker Compose

```bash
docker-compose up -d
```

### Manual Docker Build

```bash
docker build -t faq-bot .
docker run -d --env-file .env faq-bot
```

## ☁️ Cloud Deployment

### Railway

[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/new)

1. Click the button above
2. Connect your GitHub repository
3. Add environment variables
4. Deploy!

### Render

1. Create new **Web Service**
2. Connect repository
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `python bot.py`
5. Add environment variables

### VPS (Ubuntu/Debian)

```bash
chmod +x deploy.sh
./deploy.sh
```

## 🔧 Managing Content

### Via Telegram Admin Panel

Use the `/admin` command to:
- View and manage all questions
- View statistics
- Check search logs

### Via Database

```python
from database.db import SessionLocal, Question, Category
import asyncio

async def add_question():
    async with SessionLocal() as session:
        question = Question(
            category_id=1,
            question="How do I reset my password?",
            answer="Go to Settings > Security > Reset Password and follow the instructions.",
            keywords="password,reset,forgot,login"
        )
        session.add(question)
        await session.commit()

asyncio.run(add_question())
```

## 📱 Bot Commands

### User Commands
- `/start` - Start the bot
- Main menu: Categories, Search, Popular, About

### Admin Commands
- `/admin` - Open admin panel
- Manage questions and categories
- View statistics and search logs

## 🔍 Search Features

The search function looks for matches in:
- Question text
- Answer text
- Keywords (comma-separated)

All searches are logged for analytics and improving content.

## 🛠 Project Structure

```
faq-bot/
├── bot.py              # Main entry point
├── config.py           # Configuration
├── requirements.txt    # Dependencies
├── .env.example        # Environment template
├── Dockerfile          # Docker image
├── docker-compose.yml  # Docker Compose
├── deploy.sh           # VPS deployment script
├── database/
│   └── db.py          # Database models
├── handlers/
│   ├── user.py        # User handlers
│   ├── search.py      # Search functionality
│   └── admin.py       # Admin panel
└── keyboards/
    ├── user.py        # User keyboards
    └── admin.py       # Admin keyboards
```

## 📊 Analytics

Track:
- Total questions and categories
- Question views (popularity)
- Search queries (successful/failed)
- Most popular questions

## 🔒 Security

- Never commit `.env` file
- Keep `BOT_TOKEN` secret
- Restrict admin access via `ADMIN_IDS`
- Use strong database passwords in production

## 💡 Use Cases

- Customer support FAQs
- Product documentation
- Company knowledge base
- Educational Q&A
- Community help center

## 📄 License

MIT License - free to use for commercial projects!

## 🤝 Support

Created with ❤️ by [Viably](https://github.com/magnetapp/viably)

Need help? Open an issue!

---

**Made with Viably Template Generator** 🎨
