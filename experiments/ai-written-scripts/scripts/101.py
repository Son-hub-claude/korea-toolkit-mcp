# packages: python-telegram-bot
# task: Telegram bot with command handlers
import asyncio
from unittest.mock import AsyncMock, MagicMock

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (Application, CallbackQueryHandler, CommandHandler, ContextTypes,
                          MessageHandler, filters)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = InlineKeyboardMarkup([[InlineKeyboardButton("Help", callback_data="help")]])
    await update.message.reply_text("Welcome!", reply_markup=keyboard)


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(update.message.text)


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(f"You chose {query.data}")


def build_app():
    app = Application.builder().token("123456:FAKE-TOKEN").build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    return app


async def demo():
    update = MagicMock()
    update.message.text = "hi there"
    update.message.reply_text = AsyncMock()
    await start(update, MagicMock())
    await echo(update, MagicMock())
    for call in update.message.reply_text.await_args_list:
        print(call.args, sorted(call.kwargs))


app = build_app()
print("handlers:", [type(h).__name__ for h in app.handlers[0]])
asyncio.run(demo())
