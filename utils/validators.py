"""Валидация данных"""
from datetime import datetime

def validate_date_time(date_str: str, time_str: str) -> tuple[bool, datetime | None, str | None]:
    """Валидация даты и времени"""
    try:
        # Парсинг даты (формат: DD.MM.YYYY)
        day, month, year = map(int, date_str.split('.'))
        date = datetime(year, month, day)
        
        # Парсинг времени (формат: HH:MM)
        hour, minute = map(int, time_str.split(':'))
        date = date.replace(hour=hour, minute=minute)
        
        # Проверка, что дата в будущем
        if date <= datetime.now():
            return False, None, "Дата и время должны быть в будущем"
        
        return True, date, None
    except ValueError:
        return False, None, "Неверный формат даты или времени. Используйте DD.MM.YYYY и HH:MM"
    except Exception as e:
        return False, None, f"Ошибка: {str(e)}"

