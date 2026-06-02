# Используем образ Python 3.10-slim в качестве базового
FROM python:3.10-slim

# Копирование файлов приложения
COPY . /tg_facbam_bot
WORKDIR /tg_facbam_bot


# Устанавливаем зависимости Python
RUN pip install --no-cache-dir -r requirements.txt

# Установка зависимостей приложения
#ENV $(cat /project_tg_diet_bot/.env | xargs)


# Указываем главный скрипт для запуска
CMD ["python3", "main.py"]