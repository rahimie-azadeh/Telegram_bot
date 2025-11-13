import logging
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    ContextTypes,
    MessageHandler,
    CommandHandler,
    filters,
)
import emoji

# ---------------- CONFIG ----------------
TOKEN = "8490989237:AAFnNEmhLglJOvhUydUWTOk20B7a_htSCPE"
CHAT_ID1 = -1001152750786  # گروه اول
CHAT_ID2 = -1001903540981  # گروه دوم
IGNORE_ADMINS = True
# ----------------------------------------

# لاگ‌ها برای بررسی در ترمینال
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# ----------------- توابع -----------------

async def send_msg(context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=CHAT_ID1, text="https://t.me/+RLWUwiakqnIktgQB ✅ https://t.me/+7iUIa5H39hoyNmQ0 ")
    await context.bot.send_message(chat_id=CHAT_ID2, text="https://t.me/+7iUIa5H39hoyNmQ0 ✅ ")

async def start_timer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.job_queue.run_repeating(send_msg, interval=259200, first=5)
    await update.message.reply_text("⏰ تایمر فعال شد ✅")

def is_only_emoji(s: str) -> bool:
    s = s.strip()
    if not s:
        return False
    # همه کاراکترها باید ایموجی یا فاصله باشند
    return all(char in emoji.EMOJI_DATA or char.isspace() for char in s)

async def check_and_delete(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    chat = update.effective_chat
    user = update.effective_user
    text = update.message.text.strip()

    logger.info(f"📩 پیام جدید از {user.id} در {chat.id}: {repr(text)}")

    # ادمین‌ها حذف نشن
    if IGNORE_ADMINS:
        try:
            member = await context.bot.get_chat_member(chat.id, user.id)
            if member.status in ("administrator", "creator"):
                return
        except Exception as e:
            logger.error(e)

    # اگر پیام فقط ایموجی است → حذفش کن
    if is_only_emoji(text):
        try:
            await update.message.delete()
            logger.info(f"🚫 پیام فقط ایموجی از {user.id} حذف شد: {text}")
        except Exception as e:
            logger.error(f"❌ خطا در حذف پیام: {e}")

async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✅ ربات فعال است")

# ----------------- اجرای اصلی -----------------
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    # دستورها
    app.add_handler(CommandHandler("start_timer", start_timer))
    app.add_handler(CommandHandler("ping", ping))

    # فیلتر پیام‌های متنی در گروه خاص
    app.add_handler(MessageHandler(filters.TEXT , check_and_delete))

    logger.info("🚀 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()