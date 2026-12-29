import os 
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHANNEL_ID = os.environ["CHANNEL_ID"] # যেমন: @your_channel
TT_URL = os.environ["TT_URL"]
YT_URL = os.environ["YT_URL"]
APK_FILE_ID = os.environ["APK_FILE_ID"]
FILE_CAPTION = os.environ.get("FILE_CAPTION", "🎉 আপনার ফাইল প্রস্তুত!")

def build_keyboard():
    channel_handle = CHANNEL_ID.lstrip("@")
    buttons = [
        [InlineKeyboardButton("1 Follow Our TikTok", url=TT_URL)],
        [InlineKeyboardButton("2 Join Our Channel", url=f"https://t.me/{channel_handle}")],
        [InlineKeyboardButton("3 Subscribe Our YouTube Channel", url=YT_URL)],
        [InlineKeyboardButton("✅ Verify & Unlock", callback_data="verify_unlock")],
    ]
    return InlineKeyboardMarkup(buttons)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "ফাইলটি আনলক করতে নিচের বাটনের টাস্কগুলো পূরণ করুন।\n"
        "✅ টাস্ক শেষে Verify চাপুন, সফল হলে ফাইল সাথে সাথে পেয়ে যাবেন।"
    )
    await update.message.reply_text(text, reply_markup=build_keyboard())

async def verify_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id
    await query.answer()

    try:
        member = await context.bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
        is_joined = member.status in ("member", "administrator", "creator")
    except Exception:
        is_joined = False

    if not is_joined:
        await query.message.reply_text(" আগে টেলিগ্রাম চ্যানেলে জয়েন করুন, তারপর Verify চাপুন.")
        return

    await query.message.idle.reply_document(document=APK_FILE_ID, caption=FILE_CAPTION)

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(verify_callback, pattern="^verify_unlock$"))
    app.run_polling()

if __name__ == "__main__":
    
    asyncio.run(main())
