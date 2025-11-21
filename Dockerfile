# Используем официальный образ Python
FROM python:3.13.7-slim

# Устанавливаем рабочую директорию
WORKDIR /app

# Копируем файл зависимостей
COPY requirements.txt .

# Устанавливаем зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь код приложения
COPY . .

# Создаем директорию для базы данных (будет замонтирована как volume)
RUN mkdir -p /app/data

# Запускаем бота
CMD ["python", "main.py"]
