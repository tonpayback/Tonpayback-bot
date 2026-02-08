import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton(
            "🚀 Participate in the project",
            web_app=WebAppInfo(url="https://tonpayback.pages.dev")
        )],
        [InlineKeyboardButton("ℹ️ About us", callback_data="about")],
        [InlineKeyboardButton("🆘 Support", callback_data="support")]
    ]

    await update.message.reply_text(
        "Welcome to TON PayBack 💎\n\nRECEIVE · RELAX",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
