from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ConversationHandler,
    ContextTypes,
    filters
)


TOKEN = "9104541169:AAEaoY1D-fqA02F9WNYGJWXvKigUYfb0wlw"


# Три состояния конечного автомата
MAIN_MENU, INFO, SETTINGS = range(3)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["📚 Информация", "⚙️ Настройки"]
    ]

    await update.message.reply_text(
        "🏠 Главное меню\n\n"
        "Выберите действие:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard,
            resize_keyboard=True
        )
    )

    return MAIN_MENU


async def information(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    keyboard = [
        ["⬅️ Назад"]
    ]

    await update.message.reply_text(
        "📚 Информация\n\n"
        "Это Telegram-бот с конечным автоматом "
        "из трёх состояний.\n\n"
        "Состояние 1 — Главное меню\n"
        "Состояние 2 — Информация\n"
        "Состояние 3 — Настройки",
        reply_markup=ReplyKeyboardMarkup(
            keyboard,
            resize_keyboard=True
        )
    )

    return INFO


async def settings(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    keyboard = [
        ["🔔 Уведомления", "🌐 Язык"],
        ["⬅️ Назад"]
    ]

    await update.message.reply_text(
        "⚙️ Настройки\n\n"
        "Выберите настройку:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard,
            resize_keyboard=True
        )
    )

    return SETTINGS


async def back_to_main(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    keyboard = [
        ["📚 Информация", "⚙️ Настройки"]
    ]

    await update.message.reply_text(
        "🏠 Главное меню\n\n"
        "Выберите действие:",
        reply_markup=ReplyKeyboardMarkup(
            keyboard,
            resize_keyboard=True
        )
    )

    return MAIN_MENU


async def cancel(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "Бот завершил работу.\n"
        "Для запуска снова используйте /start"
    )

    return ConversationHandler.END


def main():
    application = Application.builder().token(TOKEN).build()

    conversation_handler = ConversationHandler(
        entry_points=[
            CommandHandler("start", start)
        ],

        states={
            MAIN_MENU: [
                MessageHandler(
                    filters.Regex("^📚 Информация$"),
                    information
                ),
                MessageHandler(
                    filters.Regex("^⚙️ Настройки$"),
                    settings
                ),
            ],

            INFO: [
                MessageHandler(
                    filters.Regex("^⬅️ Назад$"),
                    back_to_main
                )
            ],

            SETTINGS: [
                MessageHandler(
                    filters.Regex("^⬅️ Назад$"),
                    back_to_main
                )
            ],
        },

        fallbacks=[
            CommandHandler("cancel", cancel)
        ]
    )

    application.add_handler(conversation_handler)

    print("Бот с конечным автоматом запущен...")

    application.run_polling()


if __name__ == "__main__":
    main()