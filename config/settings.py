"""Конфигурация бота."""
import os
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()

# Токен бота
BOT_TOKEN = os.getenv('BOT_TOKEN')

# Путь к базе данных
DB_FILE = os.getenv('DB_FILE', 'data/word_counter.db')

# Целевые слова для подсчета (поиск как подстроки, без учета регистра)
TARGET_WORDS = ['хохол', 'хохл']
