"""
Führerschein Quiz Telegram Bot
A multilingual German driving test quiz bot with free/premium model.
Supports: Badini, Sorani, Arabic, English.
"""

import os
import json
import random
import logging
from pathlib import Path
from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

from questions import QUESTIONS, FREE_QUESTION_LIMIT

# Load environment variables
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

# Setup logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# Data persistence path
DATA_DIR = Path(__file__).parent / "data"
USERS_FILE = DATA_DIR / "users.json"


# ============================================================
# TRANSLATIONS - All UI messages in 4 languages
# ============================================================
TRANSLATIONS = {
    "welcome": {
        "badini": "🎓 Bi xêr hatî bo Bota Îmtîhana Şofêriyê ya Almanyayê!\n\nJi kerema xwe zimanê xwe hilbijêre:",
        "sorani": "🎓 بەخێرهاتیت بۆ بۆتی تاقیکردنەوەی ئیمتحانی شوفێری ئەڵمانیا!\n\nتکایە زمانەکەت هەڵبژێرە:",
        "arabic": "🎓 مرحباً بك في بوت اختبار رخصة القيادة الألمانية!\n\nيرجى اختيار لغتك:",
        "english": "🎓 Welcome to the German Driving Test Quiz Bot!\n\nPlease choose your language:",
    },
    "language_set": {
        "badini": "✅ Ziman hat guhertin bo Badînî. Niha em dest bi pirsên te bikin!\n\nBifikire: Pirs bi Almanî ne (wek îmtîhana rastî). Şîretên bi zimanê te ne.",
        "sorani": "✅ زمان گۆڕدرا بۆ سۆرانی. ئێستا دەست بە پرسیارەکانت دەکەین!\n\nبزانە: پرسیارەکان بە ئەڵمانین (وەک تاقیکردنەوەی ڕاستەقینە). ڕوونکردنەوەکان بە زمانی تۆن.",
        "arabic": "✅ تم تغيير اللغة إلى العربية. سنبدأ الآن بأسئلتك!\n\nملاحظة: الأسئلة بالألمانية (كما في الاختبار الحقيقي). التوضيحات بلغتك.",
        "english": "✅ Language set to English. Let's start your questions!\n\nNote: Questions are in German (like the real test). Explanations are in your language.",
    },
    "correct": {
        "badini": "✅ Rast e! Aferin! 🎉",
        "sorani": "✅ ڕاستە! زۆر باشە! 🎉",
        "arabic": "✅ صحيح! أحسنت! 🎉",
        "english": "✅ Correct! Well done! 🎉",
    },
    "wrong": {
        "badini": "❌ Xelet e! Bersiva rast {correct} bû.\n\n💡 {explanation}",
        "sorani": "❌ هەڵەیە! وەڵامی دروست {correct} بوو.\n\n💡 {explanation}",
        "arabic": "❌ خطأ! الإجابة الصحيحة كانت {correct}.\n\n💡 {explanation}",
        "english": "❌ Wrong! The correct answer was {correct}.\n\n💡 {explanation}",
    },
    "next_question": {
        "badini": "Pirsa din ➡️",
        "sorani": "پرسیاری دواتر ➡️",
        "arabic": "السؤال التالي ➡️",
        "english": "Next question ➡️",
    },
    "free_limit": {
        "badini": "🔒 Te hemû 10 pirsên belaş bi kar anîn!\n\nJi bo vekirina HEMÛ 300+ pirsan, ji kerema xwe e-nameyekê bişîne bo hajani@mail.de û daxwaza Premium bikî.\n\nBuha: 10€\n\nPiştî dravdanê, te dê gihîştina tevahî werbigirî.",
        "sorani": "🔒 هەموو ١٠ پرسیاری بەخۆڕاییت بەکارهێنا!\n\nبۆ کردنەوەی هەموو ٣٠٠+ پرسیار، تکایە ئیمەیڵ بنێرە بۆ hajani@mail.de و داواکاری Premium بکە.\n\nنرخ: ١٠€\n\nدوای پارەدان، دەستگەیشتنی تەواو وەردەگریت.",
        "arabic": "🔒 لقد استخدمت جميع الأسئلة المجانية العشرة!\n\nلفتح جميع الأسئلة 300+، يرجى إرسال بريد إلكتروني إلى hajani@mail.de لطلب الوصول المميز.\n\nالتكلفة: 10€\n\nبعد الدفع، ستحصل على وصول كامل.",
        "english": "🔒 You've used all 10 free questions!\n\nTo unlock ALL 300+ questions, send an email to hajani@mail.de requesting Premium access.\n\nCost: 10€\n\nAfter payment, you will receive full access.",
    },
    "no_more_questions": {
        "badini": "🏁 Te hemû pirsên berdest qedandin! Ji bo destpêkirina ji nû ve, /start bişîne.",
        "sorani": "🏁 هەموو پرسیارە بەردەستەکانت تەواو کرد! بۆ دەستپێکردنەوە، /start بنێرە.",
        "arabic": "🏁 لقد أنهيت جميع الأسئلة المتاحة! لإعادة البدء، أرسل /start.",
        "english": "🏁 You've finished all available questions! To restart, send /start.",
    },
    "question_header": {
        "badini": "📝 Pirsa {num}/{total} — [{category}]",
        "sorani": "📝 پرسیاری {num}/{total} — [{category}]",
        "arabic": "📝 السؤال {num}/{total} — [{category}]",
        "english": "📝 Question {num}/{total} — [{category}]",
    },
}


# ============================================================
# DATA PERSISTENCE FUNCTIONS
# ============================================================

def ensure_data_dir():
    """Create data directory if it doesn't exist."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not USERS_FILE.exists():
        USERS_FILE.write_text("{}")


def load_users() -> dict:
    """Load users from JSON file."""
    ensure_data_dir()
    try:
        return json.loads(USERS_FILE.read_text())
    except (json.JSONDecodeError, FileNotFoundError):
        return {}


def save_users(users: dict):
    """Save users to JSON file."""
    ensure_data_dir()
    USERS_FILE.write_text(json.dumps(users, indent=2, ensure_ascii=False))


def get_user(user_id: int) -> dict:
    """Get or create user data."""
    users = load_users()
    uid = str(user_id)
    if uid not in users:
        users[uid] = {
            "language": None,
            "questions_answered": 0,
            "is_premium": False,
            "username": None,
            "answered_ids": [],
        }
        save_users(users)
    return users[uid]


def update_user(user_id: int, data: dict):
    """Update user data."""
    users = load_users()
    uid = str(user_id)
    if uid not in users:
        users[uid] = {
            "language": None,
            "questions_answered": 0,
            "is_premium": False,
            "username": None,
            "answered_ids": [],
        }
    users[uid].update(data)
    save_users(users)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def get_text(key: str, lang: str, **kwargs) -> str:
    """Get translated text for the given key and language."""
    text = TRANSLATIONS.get(key, {}).get(lang, TRANSLATIONS.get(key, {}).get("english", ""))
    if kwargs:
        text = text.format(**kwargs)
    return text


def get_next_question(user_id: int) -> dict | None:
    """Get the next unanswered question for the user."""
    user = get_user(user_id)
    answered = user.get("answered_ids", [])
    is_premium = user.get("is_premium", False)

    # Filter available questions based on premium status
    if is_premium:
        available = [q for q in QUESTIONS if q["id"] not in answered]
    else:
        # Free users only get questions with id <= FREE_QUESTION_LIMIT
        available = [q for q in QUESTIONS if q["id"] <= FREE_QUESTION_LIMIT and q["id"] not in answered]

    if not available:
        return None

    # Return a random question from available ones
    return random.choice(available)


# ============================================================
# BOT COMMAND HANDLERS
# ============================================================

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command — greet user and show language selection."""
    user = update.effective_user
    user_data = get_user(user.id)
    update_user(user.id, {"username": user.username or user.first_name})

    # Show language selection buttons
    keyboard = [
        [
            InlineKeyboardButton("🇰🇼 بادینی (Badînî)", callback_data="lang_badini"),
            InlineKeyboardButton("🇰🇼 سۆرانی (Soranî)", callback_data="lang_sorani"),
        ],
        [
            InlineKeyboardButton("🇸🇦 العربية (Arabic)", callback_data="lang_arabic"),
            InlineKeyboardButton("🇬🇧 English", callback_data="lang_english"),
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    welcome_text = (
        "🎓 **Führerschein Quiz Bot**\n\n"
        "بادینی | سۆرانی | العربية | English\n\n"
        "Choose your language / زمانت هەڵبژێرە / اختر لغتك:"
    )

    await update.message.reply_text(welcome_text, reply_markup=reply_markup, parse_mode="Markdown")


async def language_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle language selection callback."""
    query = update.callback_query
    await query.answer()

    lang = query.data.replace("lang_", "")
    user_id = query.from_user.id

    # Reset user progress on language change
    update_user(user_id, {
        "language": lang,
        "questions_answered": 0,
        "answered_ids": [],
        "username": query.from_user.username or query.from_user.first_name,
    })

    # Confirm language and send first question
    text = get_text("language_set", lang)
    await query.edit_message_text(text)

    # Send first question
    await send_question(query, context, user_id, lang)


async def send_question(query_or_update, context: ContextTypes.DEFAULT_TYPE, user_id: int, lang: str):
    """Send the next question to the user."""
    user = get_user(user_id)
    is_premium = user.get("is_premium", False)

    # Check if free limit reached
    if not is_premium and user.get("questions_answered", 0) >= FREE_QUESTION_LIMIT:
        text = get_text("free_limit", lang)
        if hasattr(query_or_update, "message") and query_or_update.message:
            await query_or_update.message.reply_text(text)
        else:
            chat_id = query_or_update.from_user.id if hasattr(query_or_update, "from_user") else user_id
            await context.bot.send_message(chat_id=chat_id, text=text)
        return

    # Get next question
    question = get_next_question(user_id)

    if question is None:
        text = get_text("no_more_questions", lang)
        if hasattr(query_or_update, "message") and query_or_update.message:
            await query_or_update.message.reply_text(text)
        else:
            chat_id = query_or_update.from_user.id if hasattr(query_or_update, "from_user") else user_id
            await context.bot.send_message(chat_id=chat_id, text=text)
        return

    # Determine total questions available
    total = FREE_QUESTION_LIMIT if not is_premium else len(QUESTIONS)
    num = user.get("questions_answered", 0) + 1

    # Format question header
    header = get_text("question_header", lang, num=num, total=total, category=question["category"])

    # Build question text
    question_text = f"{header}\n\n❓ {question['question_de']}\n"

    # Build answer buttons
    keyboard = []
    for option in question["options"]:
        letter = option[0]  # A, B, C, or D
        keyboard.append([
            InlineKeyboardButton(option, callback_data=f"answer_{question['id']}_{letter}")
        ])
    reply_markup = InlineKeyboardMarkup(keyboard)

    # Send the question
    chat_id = user_id
    await context.bot.send_message(chat_id=chat_id, text=question_text, reply_markup=reply_markup)


async def answer_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle answer selection callback."""
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id
    user = get_user(user_id)
    lang = user.get("language", "english")

    # Parse callback data: answer_{question_id}_{letter}
    parts = query.data.split("_")
    if len(parts) != 3:
        return

    question_id = int(parts[1])
    chosen_letter = parts[2]

    # Find the question
    question = next((q for q in QUESTIONS if q["id"] == question_id), None)
    if not question:
        return

    # Check if correct
    correct_letter = question["correct"]
    explanation = question["explanation"].get(lang, question["explanation"]["english"])

    if chosen_letter == correct_letter:
        response_text = get_text("correct", lang)
        response_text += f"\n\n💡 {explanation}"
    else:
        correct_option = next((o for o in question["options"] if o.startswith(correct_letter)), "")
        response_text = get_text("wrong", lang, correct=correct_option, explanation=explanation)

    # Update user progress
    answered_ids = user.get("answered_ids", [])
    if question_id not in answered_ids:
        answered_ids.append(question_id)
        update_user(user_id, {
            "questions_answered": user.get("questions_answered", 0) + 1,
            "answered_ids": answered_ids,
        })

    # Add "Next question" button
    next_btn_text = get_text("next_question", lang)
    keyboard = [[InlineKeyboardButton(next_btn_text, callback_data="next_question")]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await query.edit_message_text(text=response_text, reply_markup=reply_markup)


async def next_question_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle 'Next question' button press."""
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id
    user = get_user(user_id)
    lang = user.get("language", "english")

    await send_question(query, context, user_id, lang)


# ============================================================
# ADMIN COMMANDS
# ============================================================

def is_admin(user_id: int) -> bool:
    """Check if user is the admin."""
    return user_id == ADMIN_ID


async def approve_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Admin command: /approve <user_id> — Grant premium access."""
    if not is_admin(update.effective_user.id):
        await update.message.reply_text("⛔ You are not authorized to use this command.")
        return

    if not context.args:
        await update.message.reply_text("Usage: /approve <user_id>")
        return

    try:
        target_id = int(context.args[0])
    except ValueError:
        await update.message.reply_text("❌ Invalid user ID. Must be a number.")
        return

    user = get_user(target_id)
    update_user(target_id, {"is_premium": True})

    await update.message.reply_text(f"✅ User {target_id} has been granted Premium access!")

    # Notify the user
    try:
        lang = user.get("language", "english")
        notifications = {
            "badini": "🎉 Pîroz be! Hesabê te hat guhertin bo Premium. Niha tu dikarî hemû pirsan bibînî!",
            "sorani": "🎉 پیرۆزە! هەژمارەکەت بوو بە Premium. ئێستا دەتوانیت هەموو پرسیارەکان ببینیت!",
            "arabic": "🎉 مبروك! تمت ترقية حسابك إلى Premium. يمكنك الآن الوصول لجميع الأسئلة!",
            "english": "🎉 Congratulations! Your account has been upgraded to Premium. You can now access all questions!",
        }
        await context.bot.send_message(chat_id=target_id, text=notifications.get(lang, notifications["english"]))
    except Exception as e:
        logger.warning(f"Could not notify user {target_id}: {e}")


async def revoke_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Admin command: /revoke <user_id> — Remove premium access."""
    if not is_admin(update.effective_user.id):
        await update.message.reply_text("⛔ You are not authorized to use this command.")
        return

    if not context.args:
        await update.message.reply_text("Usage: /revoke <user_id>")
        return

    try:
        target_id = int(context.args[0])
    except ValueError:
        await update.message.reply_text("❌ Invalid user ID. Must be a number.")
        return

    update_user(target_id, {"is_premium": False})
    await update.message.reply_text(f"✅ Premium access revoked for user {target_id}.")


async def users_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Admin command: /users — List all users and their status."""
    if not is_admin(update.effective_user.id):
        await update.message.reply_text("⛔ You are not authorized to use this command.")
        return

    users = load_users()

    if not users:
        await update.message.reply_text("📭 No users registered yet.")
        return

    text = "👥 **Registered Users:**\n\n"
    for uid, data in users.items():
        status = "⭐ Premium" if data.get("is_premium") else "🆓 Free"
        username = data.get("username", "Unknown")
        lang = data.get("language", "not set")
        answered = data.get("questions_answered", 0)
        text += f"• `{uid}` — @{username}\n  {status} | 🌐 {lang} | ✅ {answered} answered\n\n"

    # Split message if too long (Telegram limit is 4096 chars)
    if len(text) > 4000:
        for i in range(0, len(text), 4000):
            await update.message.reply_text(text[i:i+4000], parse_mode="Markdown")
    else:
        await update.message.reply_text(text, parse_mode="Markdown")


async def broadcast_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Admin command: /broadcast <message> — Send message to all users."""
    if not is_admin(update.effective_user.id):
        await update.message.reply_text("⛔ You are not authorized to use this command.")
        return

    if not context.args:
        await update.message.reply_text("Usage: /broadcast <message>")
        return

    message = " ".join(context.args)
    users = load_users()
    sent = 0
    failed = 0

    for uid in users:
        try:
            await context.bot.send_message(chat_id=int(uid), text=f"📢 {message}")
            sent += 1
        except Exception as e:
            logger.warning(f"Failed to send broadcast to {uid}: {e}")
            failed += 1

    await update.message.reply_text(
        f"📢 Broadcast sent!\n✅ Delivered: {sent}\n❌ Failed: {failed}"
    )


# ============================================================
# CALLBACK ROUTER
# ============================================================

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Route all callback queries to the appropriate handler."""
    query = update.callback_query
    data = query.data

    if data.startswith("lang_"):
        await language_callback(update, context)
    elif data.startswith("answer_"):
        await answer_callback(update, context)
    elif data == "next_question":
        await next_question_callback(update, context)


# ============================================================
# ERROR HANDLER
# ============================================================

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Log errors and notify admin if possible."""
    logger.error(f"Exception while handling an update: {context.error}")
    if update and update.effective_user:
        try:
            await context.bot.send_message(
                chat_id=update.effective_user.id,
                text="⚠️ An error occurred. Please try again with /start.",
            )
        except Exception:
            pass


# ============================================================
# MAIN — Application setup and run
# ============================================================

def main():
    """Start the bot."""
    if not BOT_TOKEN:
        print("❌ ERROR: BOT_TOKEN not found in .env file!")
        print("Please copy .env.example to .env and add your bot token.")
        return

    if ADMIN_ID == 0:
        print("⚠️ WARNING: ADMIN_ID not set. Admin commands will not work.")

    # Ensure data directory exists
    ensure_data_dir()

    # Build the application
    application = Application.builder().token(BOT_TOKEN).build()

    # Register command handlers
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("approve", approve_command))
    application.add_handler(CommandHandler("revoke", revoke_command))
    application.add_handler(CommandHandler("users", users_command))
    application.add_handler(CommandHandler("broadcast", broadcast_command))

    # Register callback query handler (buttons)
    application.add_handler(CallbackQueryHandler(button_callback))

    # Register error handler
    application.add_error_handler(error_handler)

    # Start the bot
    print("🤖 Führerschein Quiz Bot is running...")
    print(f"📊 Questions loaded: {len(QUESTIONS)}")
    print(f"🆓 Free questions: {FREE_QUESTION_LIMIT}")
    print(f"👑 Admin ID: {ADMIN_ID}")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
