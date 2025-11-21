"""Обработчики команд бота."""
from telegram import Update
from telegram.ext import ContextTypes
from utils.database import Database
from config.settings import DB_FILE, TARGET_WORDS


db = Database(DB_FILE)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start."""
    words_list = ', '.join(f'"{w}"' for w in TARGET_WORDS)
    welcome_message = f"""
🤖 Привет! Я бот для подсчета слов: {words_list}

📊 Доступные команды:
/stats - показать статистику чата
/top - топ пользователей по упоминаниям
/help - справка

Просто добавьте меня в чат, и я начну считать!
    """
    await update.message.reply_text(welcome_message)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /help."""
    words_list = ', '.join(f'"{w}"' for w in TARGET_WORDS)
    help_message = f"""
📖 Справка по боту

Я автоматически считаю упоминания слов: {words_list}
(Поиск работает в любом регистре и внутри слов)

Команды:
/start - начало работы с ботом
/stats - статистика по текущему чату
/top - топ-10 пользователей
/help - эта справка

Бот работает автоматически и не требует дополнительной настройки.
    """
    await update.message.reply_text(help_message)


async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /stats."""
    chat_id = update.effective_chat.id
    stats = db.get_chat_stats(chat_id)
    
    words_list = ', '.join(f'"{w}"' for w in TARGET_WORDS)
    if stats:
        count, chat_title = stats
        message = f"""
📊 Статистика чата "{chat_title}"

Слова {words_list} были упомянуты: {count} раз(а)
        """
    else:
        message = f'В этом чате пока не было упоминаний слов {words_list}.'
    
    await update.message.reply_text(message)


async def top_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /top."""
    chat_id = update.effective_chat.id
    top_users = db.get_top_users(chat_id, limit=10)
    
    words_list = ', '.join(f'"{w}"' for w in TARGET_WORDS)
    if not top_users:
        message = f'В этом чате пока не было упоминаний слов {words_list}.'
    else:
        message = f'🏆 Топ-{len(top_users)} по упоминаниям слов {words_list}:\n\n'
        for idx, (name, count) in enumerate(top_users, 1):
            emoji = "🥇" if idx == 1 else "🥈" if idx == 2 else "🥉" if idx == 3 else f"{idx}."
            message += f'{emoji} {name}: {count} раз(а)\n'
    
    await update.message.reply_text(message)
