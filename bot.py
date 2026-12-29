import asyncio
import random
import os
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiohttp import web

# Render muhitidan tokenni o'qiydi, agar topmasa, qo'lda kiritilganini oladi
BOT_TOKEN = os.getenv("BOT_TOKEN", "BU_YERGA_BOTFATHER_DAN_OLGAN_TOKENINGIZNI_QOYING")

FACTS = [
    "🐙 Ahtapotlarning 3 ta yuragi va ko'k qoni bor.",
    "🍯 Asal hech qachon buzilmaydi. 3000 yillik asalni ham yeyish mumkin!",
    "🧠 Inson miyasi kun davomida taxminan 70,000 ta fikr ishlab chiqaradi.",
    "🍓 Qulupnay yagona meva bo'lib, urug'lari tashqarida joylashgan.",
    "🦈 Akulalar dinozavrlardan ham oldinroq paydo bo'lgan."
]

ADVICES = [
    "💧 Bugun kamida 8 stakan suv ichishga harakat qiling!",
    "📚 Bugun hech bo'lmasa 10 sahifa kitob o'qing.",
    "🚶‍♂️ Toza havoda 20 daqiqa sayr qiling.",
    "😊 Bugun o'zingizga va yaqinlaringizga tabassum qiling."
]

MAGIC_ANSWERS = [
    "✅ Ha, albatta!", "❌ Yo'q, umid qilmang.", "🤔 Ehtimol, vaqt ko'rsatadi...",
    "🔮 Yulduzlar 'HA' deyapti!", "🍀 Omad sizga kulib boqadi!"
]

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔮 Sehrli Shar", callback_data="magic_info"),
         InlineKeyboardButton(text="💡 Maslahat", callback_data="advice")],
        [InlineKeyboardButton(text="🧠 Qiziqarli Fakt", callback_data="fact")]
    ])
    await message.answer(
        f"Assalomu alaykum, <b>{message.from_user.full_name}</b>! 👋\n\n"
        "Men <b>Dono va Sehrli Shar</b> botiman. 🧿\n"
        "Meng savol yozing yoki tugmalarni bosing:",
        reply_markup=keyboard,
        parse_mode="HTML"
    )

@dp.callback_query(F.data.in_(["fact", "advice", "magic_info"]))
async def process_callbacks(callback: types.CallbackQuery):
    if callback.data == "fact":
        await callback.message.answer(f"🧠 <b>Fakt:</b>\n\n{random.choice(FACTS)}", parse_mode="HTML")
    elif callback.data == "advice":
        await callback.message.answer(f"💡 <b>Maslahat:</b>\n\n{random.choice(ADVICES)}", parse_mode="HTML")
    elif callback.data == "magic_info":
        await callback.message.answer("🔮 Menga istalgan savolingizni yozing!")
    await callback.answer()

@dp.message(F.text)
async def magic_ball(message: types.Message):
    answer = random.choice(MAGIC_ANSWERS)
    await message.answer(f"🔮 <b>Sehrli Shar javobi:</b>\n\n{answer}", parse_mode="HTML")

# --- RENDER UCHUN KEEP-ALIVE VEB-SERVER ---
async def handle_request(request):
    return web.Response(text="Bot muvaffaqiyatli ishlab turibdi! 🚀")

async def start_web_server():
    app = web.Application()
    app.router.add_get('/', handle_request)
    runner = web.AppRunner(app)
    await runner.setup()
    # Render PORT muhit o'zgaruvchisini avtomatik beradi
    port = int(os.getenv("PORT", 8080))
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()
    print(f"✅ Veb-server {port}-portda ishga tushdi (Render keep-alive)")

async def main():
    # Veb-serverni fon vazifasi (background task) sifatida ishga tushiramiz
    asyncio.create_task(start_web_server())
    print("✅ Bot muvaffaqiyatli ishga tushdi!")
    await dp.start_polling(bot)
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("❌ Bot to'xtatildi.")