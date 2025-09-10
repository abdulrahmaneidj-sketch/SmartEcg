import os
import openai
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

# جلب المتغيرات من Railway Variables
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# تهيئة البوت والذكاء الاصطناعي
bot = Bot(token=TELEGRAM_BOT_TOKEN)
dp = Dispatcher(bot)
openai.api_key = OPENAI_API_KEY

# الرد على أي رسالة
@dp.message_handler()
async def handle_message(message: types.Message):
    try:
        response = openai.Completion.create(
            model="text-davinci-003",
            prompt=f"Answer this question about ECG in detail: {message.text}",
            max_tokens=250
        )
        await message.answer(response["choices"][0]["text"].strip())
    except Exception as e:
        await message.answer("في مشكلة: " + str(e))

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
