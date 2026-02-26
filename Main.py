from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

TOKEN = os.getenv("8548437636:AAFOcN3aGXGQJ7lTHAeQSjjAdJi5j92QzNw")

async def gm(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Good Morning ☀️")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("p", gm))

print("SIAP MELAYANI")
app.run_polling()
