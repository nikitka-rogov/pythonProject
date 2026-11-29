from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)


TOKEN = "9104541169:AAEaoY1D-fqA02F9WNYGJWXvKigUYfb0wlw"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("📚 Информация", callback_data="info"),
            InlineKeyboardButton("👨‍💻 О программе", callback_data="about")
        ],
        [
            InlineKeyboardButton("❌ Закрыть", callback_data="close")
        ]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Привет! 👋\n"
        "Я учебный Telegram-бот.\n"
        "Выбери действие:",
        reply_markup=reply_markup
    )


async def button_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query

    await query.answer()

    if query.data == "info":
        await query.edit_message_text(
            "📚 Информация\n\n"
            "Этот бот разработан в рамках лабораторной работы."
        )

    elif query.data == "about":
        await query.edit_message_text(
            "👨‍💻 О программе\n\n"
            "Бот написан на Python "
            "с использованием библиотеки python-telegram-bot."
        )

    elif query.data == "close":
        await query.edit_message_text(
            "Меню закрыто. Чтобы открыть его снова, "
            "введи команду /start"
        )


def main():
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(
        CallbackQueryHandler(button_handler)
    )

    print("Бот запущен...")

    application.run_polling()


if __name__ == "__main__":
    main()