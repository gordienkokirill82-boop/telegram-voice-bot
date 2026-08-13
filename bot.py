import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.types.input_file import FSInputFile

TOKEN = "8678783202:AAF8zvvsPcb17lTh30-1Ue_y1_-qa7BNmws"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(F.new_chat_members)
async def welcome(message: Message):
    voice = FSInputFile ("voice.ogg")

    await bot.send_voice(
        chat_id=message.chat.id,
        voice=voice
    )

async def main():
    await dp.start_polling(bot)

__if name__ == "__main__":
    asyncio.run(main())