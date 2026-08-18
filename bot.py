import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎟️ بويا باس", callback_data="pass")],
        [InlineKeyboardButton("🎮 فعاليات البويا باس", callback_data="events")],
        [InlineKeyboardButton("💎 شحن جواهر", callback_data="diamonds")],
        [InlineKeyboardButton("💎 العضوية الأسبوعية", callback_data="weekly")],
        [InlineKeyboardButton("💎 العضوية الشهرية", callback_data="monthly")],
    ]

    await update.message.reply_text(
        "⚡ أهلاً بيك بـ 𝑨𝑴 ستور ⚡\n\nاختار الخدمة اللي تريدها 👇",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    messages = {
        "pass": """🔥 بويا باس — AM ستور 🔥

💵 السعر:
• خارج العراق: 2$
• داخل العراق: 2,000 دينار

📦 طريقة التسليم:
1️⃣ تراسلنا خاص.
2️⃣ تدفع السعر.
3️⃣ ترسل الـ ID مال حسابك.
4️⃣ نضيفك باللعبة.
5️⃣ يتم تسليم البويا باس إلك ✅""",

        "events": """🎮 فعاليات البويا باس — AM ستور 🔥

كل فترة راح نسويلكم فعاليات خاصة 🎉

🏆 مثل:
• رومات جلد 🔫
• قيام وجلوس 🎯
• استبعاد ⚡
• وغيرها من الفعاليات

🥇🥈 الفائزين: شخصين""",

        "diamonds": """💎 شحن الجواهر — AM ستور 💎

🔹 الشحن يكون من داخل حسابك مباشرة.
🔹 السعر يعتمد على كمية الجواهر اللي تطلبها.

🔐 للثقة:
قبل عملية الشحن، نرسلك إثباتات وعمليات الشحن السابقة.

📩 راسلنا وحدد عدد الجواهر اللي تريدها.""",

        "weekly": """💎 العضوية الأسبوعية — AM ستور 💎

💰 السعر: 5,000 دينار عراقي

🔹 يتم تفعيلها من داخل حسابك مباشرة.

💎 الجواهر:
• أول مرة: 550 جوهرة
• مو أول مرة: 450 جوهرة

🔐 قبل التفعيل نرسلك آخر عمليات التفعيل.""",

        "monthly": """💎 العضوية الشهرية — AM ستور 💎

💰 السعر: 15,000 دينار عراقي

🔹 يتم تفعيلها من داخل حسابك مباشرة.

💎 الجواهر:
• أول مرة: 2,700 جوهرة
• مو أول مرة: 2,600 جوهرة

🔐 قبل التفعيل نرسلك آخر عمليات التفعيل."""
    }

    await query.edit_message_text(messages[query.data])

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(buttons))

app.run_polling()
