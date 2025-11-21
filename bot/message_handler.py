"""Обработчик сообщений."""
from telegram import Update
from telegram.ext import ContextTypes
from utils.database import Database
from utils.text_utils import count_words_occurrences
from config.settings import DB_FILE, TARGET_WORDS


db = Database(DB_FILE)


async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик всех текстовых сообщений."""
    # Пропускаем сообщения без текста
    if not update.message or not update.message.text:
        return
    
    text = update.message.text
    chat = update.effective_chat
    user = update.effective_user
    
    # Считаем количество вхождений целевых слов
    word_count = count_words_occurrences(text, TARGET_WORDS)
    
    if word_count > 0:
        # Обновляем статистику чата
        db.increment_chat_count(
            chat_id=chat.id,
            chat_title=chat.title or chat.first_name or "Unknown",
            count=word_count
        )
        
        # Обновляем статистику пользователя
        db.increment_user_count(
            chat_id=chat.id,
            user_id=user.id,
            username=user.username,
            first_name=user.first_name or "Unknown",
            count=word_count
        )
