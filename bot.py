from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

API_TOKEN = "8648232711:AAEnoZbk7i-egoRKXNbVmbD0fHNPQgZ6sOw"

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer("🎶 Я создам для тебя песню!\n\nНапиши тему")

@dp.message_handler()
async def all_messages(message: types.Message):
    await message.answer("⏳ Генерирую песню...")

if __name__ == "__main__":
    executor.start_polling(dp)