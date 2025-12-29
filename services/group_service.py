"""Сервис для работы с группой"""
from telegram import Bot
from database.db import get_session
from database.queries import get_all_clients
from config import GROUP_CHAT_ID

async def get_group_info(bot: Bot) -> str:
    """Получить информацию о группе"""
    if not GROUP_CHAT_ID:
        return "❌ Группа не настроена. Укажите GROUP_CHAT_ID в .env"
    
    try:
        chat = await bot.get_chat(GROUP_CHAT_ID)
        members_count = await bot.get_chat_member_count(GROUP_CHAT_ID)
        
        async with get_session() as session:
            clients = await get_all_clients(session)
            clients_count = len(clients)
        
        info = f"👥 <b>Информация о группе</b>\n\n"
        info += f"📝 Название: {chat.title}\n"
        info += f"👤 Участников в группе: {members_count}\n"
        info += f"📋 Клиентов в базе: {clients_count}\n"
        info += f"🆔 Chat ID: {GROUP_CHAT_ID}"
        
        return info
    except Exception as e:
        return f"❌ Ошибка при получении информации о группе: {str(e)}"

async def send_announcement(bot: Bot, message: str) -> tuple[bool, str]:
    """Отправить объявление в группу"""
    if not GROUP_CHAT_ID:
        return False, "Группа не настроена"
    
    try:
        await bot.send_message(
            chat_id=GROUP_CHAT_ID,
            text=message,
            parse_mode="HTML"
        )
        return True, "Объявление успешно отправлено"
    except Exception as e:
        return False, f"Ошибка при отправке: {str(e)}"

