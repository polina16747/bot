import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ConversationHandler
from config import BOT_TOKEN
from handlers import (
    start, tomorrow_schedule, check_changes, forgot_pair, 
    help_command, clear_schedule, add_pair_start, add_pair_subject,
    add_pair_time, add_pair_room, cancel, SUBJECT, TIME, ROOM
)

# Настройка логирования
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", 
    level=logging.INFO
)

def main():
    print("🚀 Бот запускается...")
    
    application = Application.builder().token(BOT_TOKEN).build()
    
    # ConversationHandler для добавления пары
    conv_handler = ConversationHandler(
        entry_points=[
            CommandHandler("add", add_pair_start),
            MessageHandler(filters.Regex("^➕ Добавить пару$"), add_pair_start)
        ],
        states={
            SUBJECT: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, add_pair_subject)
            ],
            TIME: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, add_pair_time)
            ],
            ROOM: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, add_pair_room)
            ],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )
    
    application.add_handler(conv_handler)
    
    # Обработчики команд и кнопок
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.Regex("^📅 Расписание на завтра$"), tomorrow_schedule))
    application.add_handler(CommandHandler("tomorrow", tomorrow_schedule))
    application.add_handler(MessageHandler(filters.Regex("^🔄 Замены$"), check_changes))
    application.add_handler(CommandHandler("changes", check_changes))
    application.add_handler(MessageHandler(filters.Regex("^💡 Что забыл\?$"), forgot_pair))
    application.add_handler(CommandHandler("forgot", forgot_pair))
    application.add_handler(MessageHandler(filters.Regex("^🗑️ Очистить расписание$"), clear_schedule))
    application.add_handler(CommandHandler("clear", clear_schedule))
    application.add_handler(MessageHandler(filters.Regex("^❓ Помощь$"), help_command))
    application.add_handler(CommandHandler("help", help_command))
    
    print("✅ бот запущен и ожидает команды...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()