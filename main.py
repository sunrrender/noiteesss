
import os
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command
from dotenv import load_dotenv

# Загружаем переменные окружения из .env
load_dotenv()

# Получаем токен из переменной окружения
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Проверка токена
if not BOT_TOKEN or len(BOT_TOKEN) < 10:
    raise ValueError("❌ BOT_TOKEN не установлен! Добавьте его в .env файл")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
notes = {}

@dp.message(Command("start"))
async def start(message: Message):
    user_id = message.from_user.id
    if user_id not in notes:
        notes[user_id] = []
    await message.answer(
        "✅ Бот для заметок запущен!\n"
        "📝 Просто напишите текст — сохраню как заметку.\n"
        "📖 /notes — посмотреть все заметки\n"
        "🗑️ /clear — удалить все заметки"
    )

@dp.message(Command("notes"))
async def show_notes(message: Message):
    user_id = message.from_user.id
    if user_id not in notes or not notes[user_id]:
        await message.answer("📭 Нет заметок.")
        return
    text = "📝 Ваши заметки:\n\n" + "\n".join(f"{i}. {n}" for i, n in enumerate(notes[user_id], 1))
    await message.answer(text)

@dp.message(Command("clear"))
async def clear_notes(message: Message):
    notes[message.from_user.id] = []
    await message.answer("🗑️ Заметки удалены.")

@dp.message()
async def save_note(message: Message):
    if message.text.startswith("/"): return
    user_id = message.from_user.id
    if user_id not in notes:
        notes[user_id] = []
    notes[user_id].append(message.text)
    await message.answer(f"✅ Сохранено! Всего: {len(notes[user_id])}")

async def main():
    print("🚀 Бот запущен на Railway")
    try:
        await dp.start_polling(bot)
    except Exception as e:
        print(f"❌ КРИТИЧЕСКАЯ ОШИБКА: {e}")
        raise

if __name__ == "__main__":
    asyncio.run(main())
