from aiogram import Bot, Dispatcher, executor, types
import asyncio

TOKEN = 'YOUR_TOKEN_HERE'

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.reply('Привет! Я простой бот 🚀')

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
