"""Configuration settings"""
import os
from dotenv import load_dotenv

load_dotenv()

# Bot settings
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN")
ADMIN_IDS = [int(x) for x in os.getenv("ADMIN_IDS", "").split(",") if x]

# Database settings
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///faq.db")

# Bot settings
BOT_NAME = os.getenv("BOT_NAME", "FAQ Bot")
WELCOME_MESSAGE = os.getenv("WELCOME_MESSAGE", "👋 Welcome! Ask me anything or browse categories.")
