neda nia
11:49 AM
import os
from telegram import Update
from telegram.ext import (
   Application,
   CommandHandler,
   ContextTypes
)
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
   await update.message.reply_text(
       "Welcome to Academy Quiz Maker! 🎓"
   )
async def chat_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
   await update.message.reply_text(
       f"Chat ID: {update.effective_chat.id}"
   )
def main():
   token = os.getenv("BOT_TOKEN")
   if not token:
       raise RuntimeError("BOT_TOKEN is missing")
   app = Application.builder().token(token).build()
   app.add_handler(CommandHandler("start", start))
   app.add_handler(CommandHandler("id", chat_id))
   app.run_polling()
if __name__ == "__main__":
   main()
has context menu
