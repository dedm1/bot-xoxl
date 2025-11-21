"""Утилиты для работы с текстом."""
import re
from typing import List


def count_words_occurrences(text: str, words: List[str]) -> int:
    """
    Подсчитать количество вхождений слов в тексте (как подстроки, без учета регистра).
    
    Args:
        text: Текст для поиска
        words: Список слов для подсчета
        
    Returns:
        Количество вхождений всех слов
    """
    if not text or not words:
        return 0
    
    text_lower = text.lower()
    total_count = 0
    
    for word in words:
        if not word:
            continue
        word_lower = word.lower()
        # Считаем все вхождения подстроки
        count = text_lower.count(word_lower)
        total_count += count
    
    return total_count


def find_word_variations(text: str, words: List[str]) -> List[str]:
    """
    Найти все вариации слов в тексте.
    
    Args:
        text: Текст для поиска
        words: Список слов для поиска
        
    Returns:
        Список найденных фрагментов
    """
    if not text or not words:
        return []
    
    found = []
    for word in words:
        if not word:
            continue
        # Ищем слово как подстроку, без учета регистра
        pattern = re.escape(word)
        matches = re.findall(pattern, text, re.IGNORECASE)
        found.extend(matches)
    
    return found
