"""Модуль для работы с базой данных."""
import sqlite3
import os
from typing import List, Tuple, Optional


class Database:
    """Класс для работы с базой данных SQLite."""
    
    def __init__(self, db_file: str):
        """
        Инициализация базы данных.
        
        Args:
            db_file: Путь к файлу базы данных
        """
        self.db_file = db_file
        # Создаем директорию, если её нет
        os.makedirs(os.path.dirname(db_file), exist_ok=True)
        self._create_tables()
    
    def _create_tables(self):
        """Создание таблиц в базе данных."""
        with sqlite3.connect(self.db_file) as conn:
            cursor = conn.cursor()
            
            # Таблица для хранения счетчиков по чатам
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS chat_stats (
                    chat_id INTEGER PRIMARY KEY,
                    chat_title TEXT,
                    total_count INTEGER DEFAULT 0,
                    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Таблица для хранения счетчиков по пользователям в чатах
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS user_stats (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    chat_id INTEGER,
                    user_id INTEGER,
                    username TEXT,
                    first_name TEXT,
                    count INTEGER DEFAULT 0,
                    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(chat_id, user_id)
                )
            ''')
            
            conn.commit()
    
    def increment_chat_count(self, chat_id: int, chat_title: str, count: int = 1):
        """
        Увеличить счетчик для чата.
        
        Args:
            chat_id: ID чата
            chat_title: Название чата
            count: Количество для добавления
        """
        with sqlite3.connect(self.db_file) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO chat_stats (chat_id, chat_title, total_count)
                VALUES (?, ?, ?)
                ON CONFLICT(chat_id) DO UPDATE SET
                    total_count = total_count + ?,
                    chat_title = ?,
                    last_updated = CURRENT_TIMESTAMP
            ''', (chat_id, chat_title, count, count, chat_title))
            conn.commit()
    
    def increment_user_count(self, chat_id: int, user_id: int, 
                           username: Optional[str], first_name: str, count: int = 1):
        """
        Увеличить счетчик для пользователя в чате.
        
        Args:
            chat_id: ID чата
            user_id: ID пользователя
            username: Username пользователя
            first_name: Имя пользователя
            count: Количество для добавления
        """
        with sqlite3.connect(self.db_file) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO user_stats (chat_id, user_id, username, first_name, count)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(chat_id, user_id) DO UPDATE SET
                    count = count + ?,
                    username = ?,
                    first_name = ?,
                    last_updated = CURRENT_TIMESTAMP
            ''', (chat_id, user_id, username, first_name, count, count, username, first_name))
            conn.commit()
    
    def get_chat_stats(self, chat_id: int) -> Optional[Tuple[int, str]]:
        """
        Получить статистику чата.
        
        Args:
            chat_id: ID чата
            
        Returns:
            Кортеж (общий счетчик, название чата) или None
        """
        with sqlite3.connect(self.db_file) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT total_count, chat_title
                FROM chat_stats
                WHERE chat_id = ?
            ''', (chat_id,))
            result = cursor.fetchone()
            return result if result else None
    
    def get_top_users(self, chat_id: int, limit: int = 10) -> List[Tuple]:
        """
        Получить топ пользователей по количеству упоминаний.
        
        Args:
            chat_id: ID чата
            limit: Количество пользователей в топе
            
        Returns:
            Список кортежей (username/имя, количество)
        """
        with sqlite3.connect(self.db_file) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT 
                    COALESCE(username, first_name) as name,
                    count
                FROM user_stats
                WHERE chat_id = ?
                ORDER BY count DESC
                LIMIT ?
            ''', (chat_id, limit))
            return cursor.fetchall()
    
    def get_all_chats_stats(self) -> List[Tuple]:
        """
        Получить статистику по всем чатам.
        
        Returns:
            Список кортежей (название чата, общий счетчик)
        """
        with sqlite3.connect(self.db_file) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT chat_title, total_count
                FROM chat_stats
                ORDER BY total_count DESC
            ''')
            return cursor.fetchall()
