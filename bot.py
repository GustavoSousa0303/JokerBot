import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from weather import get_weather
from jokes import get_joke

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Olá! Me envie /clima [cidade] ou /piada para começar!")

async def clima(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) == 0:
        await update.message.reply_text("Uso correto: /clima [cidade]")
        return
    cidade = " ".join(context.args)
    resposta = get_weather(cidade)
    await update.message.reply_text(resposta)

async def piada(update: Update, context: ContextTypes.DEFAULT_TYPE):
    resposta = get_joke()
    await update.message.reply_text(resposta)

if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("clima", clima))
    app.add_handler(CommandHandler("piada", piada))
    print("Bot rodando...")
    app.run_polling()
