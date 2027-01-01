import os
import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["🎟 ثبت‌نام در قرعه‌کشی"],
        ["📋 راهنمای خرید کد"],
        ["☎️ پشتیبانی"],
    ]

    await update.message.reply_text(
        "🎉 به ربات قرعه‌کشی برادران نامی خوش آمدید!\n\n"
        "برای شروع یکی از گزینه‌ها را انتخاب کنید.",
        reply_markup=ReplyKeyboardMarkup(
            keyboard, resize_keyboard=True
        ),
    )

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "🎟 ثبت‌نام در قرعه‌کشی":
        context.user_data["step"] = "name"
        await update.message.reply_text("نام و نام خانوادگی خود را وارد کنید:")

    elif text == "📋 راهنمای خرید کد":
        await update.message.reply_text(
            "قیمت هر کد: ۶۹۹ هزار تومان\n"
            "با خرید ۵ کد، یک کد رایگان دریافت می‌کنید.\n"
            "تأیید پرداخت توسط مدیر انجام می‌شود."
        )

    elif text == "☎️ پشتیبانی":
        await update.message.reply_text(
            "برای پشتیبانی با مدیر ربات تماس بگیرید."
        )

    elif context.user_data.get("step") == "name":
        context.user_data["name"] = text
        context.user_data["step"] = "phone"
        await update.message.reply_text("شماره موبایل خود را وارد کنید:")

    elif context.user_data.get("step") == "phone":
        context.user_data["phone"] = text
        context.user_data["step"] = None
        await update.message.reply_text(
            "اطلاعات شما دریافت شد.\n"
            "برای ادامه، منتظر راهنمایی مدیر باشید."
        )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is not configured")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, menu))
    app.run_polling()

if __name__ == "__main__":
    main()
