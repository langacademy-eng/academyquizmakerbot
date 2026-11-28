mport os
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
: python-telegram-bot==21.6 by neda nia
neda nia
11:55 AM
:
python-telegram-bot==21.6
Today
9294534980:AAEq7-1Qk7732I7Wx3NTP-ybRTJDI2bB... by neda nia
neda nia
4:42 PM
9294534980:AAEq7-1Qk7732I7Wx3NTP-ybRTJDI2bBddo
import os import re import asyncio im... by neda nia
neda nia
5:18 PM
import os
import re
import asyncio
import logging
from telegram import Update
from telegram.ext import (
   Application,
   CommandHandler,
   MessageHandler,
   ContextTypes,
   filters,
)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
drafts = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
   await update.message.reply_text(
       "Welcome to Academy Quiz Maker! 🎓\n\n"
       "Send your questions in this format:\n\n"
       "Q: What is a rabbit?\n"
       "A) An animal\n"
       "B) A car\n"
       "C) A school\n"
       "D) A book\n"
       "Correct: A\n\n"
       "Use /publish CHAT_ID to publish your quizzes."
   )

async def chat_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
   await update.message.reply_text(
       f"Chat ID: {update.effective_chat.id}"
   )

def parse_questions(text):
   blocks = re.split(r"\n\s*\n", text.strip())
   questions = []
   for block in blocks:
       lines = [line.strip() for line in block.splitlines() if line.strip()]
       if len(lines) != 6:
           raise ValueError("Each question must have 6 lines.")
       question = lines[0].removeprefix("Q:").strip()
       options = []
       for line in lines[1:5]:
           match = re.match(r"^[A-D][).:]\s*(.+)$", line)
           if not match:
               raise ValueError("Options must be labeled A, B, C, D.")
           options.append(match.group(1))
       answer_match = re.match(
           r"^Correct:\s*([A-D])$",
           lines[5],
           re.IGNORECASE
       )
       if not answer_match:
           raise ValueError("Correct answer must be A, B, C, or D.")
       correct = ord(answer_match.group(1).upper()) - ord("A")
       questions.append((question, options, correct))
   return questions

async def receive_questions(
   update: Update,
   context: ContextTypes.DEFAULT_TYPE
):
   user_id = update.effective_user.id
   drafts[user_id] = update.message.text
   await update.message.reply_text(
       "Questions received! ✅\n"
       "Now send /publish followed by your class group ID.\n\n"
       "Example:\n"
       "/publish -100123456789"
   )

async def publish(
   update: Update,
   context: ContextTypes.DEFAULT_TYPE
):
   if update.effective_chat.type != "private":
       await update.message.reply_text(
           "Please use this command in a private chat."
       )
       return
   user_id = update.effective_user.id
   if user_id not in drafts:
       await update.message.reply_text(
           "Please send your questions first."
       )
       return
   if not context.args:
       await update.message.reply_text(
           "Please provide your class group ID."
       )
       return
   try:
       target_id = int(context.args[0])
       questions = parse_questions(drafts[user_id])
       await update.message.reply_text(
           f"Publishing {len(questions)} quizzes... 🚀"
       )
       for question, options, correct in questions:
           await context.bot.send_poll(
               chat_id=target_id,
               question=question,
               options=options,
               type="quiz",
               correct_option_id=correct,
               is_anonymous=True
           )
           await asyncio.sleep(2)
       del drafts[user_id]
       await update.message.reply_text(
           "All quizzes published successfully! 🎉"
       )
   except ValueError as error:
       await update.message.reply_text(
           f"Format error: {error}\n"
           "Please check your questions and try again."
       )
   except Exception:
       logger.exception("Publishing failed")
       await update.message.reply_text(
           "Publishing failed. Please check the bot's group permissions."
       )

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
   drafts.pop(update.effective_user.id, None)
   await update.message.reply_text("Draft cancelled.")

def main():
   token = os.getenv("BOT_TOKEN")
   render_url = os.getenv("RENDER_EXTERNAL_URL")
   port = int(os.getenv("PORT", "10000"))
   if not token or not render_url:
       raise RuntimeError("BOT_TOKEN or RENDER_EXTERNAL_URL is missing")
   app = Application.builder().token(token).build()
   app.add_handler(CommandHandler("start", start))
   app.add_handler(CommandHandler("id", chat_id))
   app.add_handler(CommandHandler("publish", publish))
   app.add_handler(CommandHandler("cancel", cancel))
   app.add_handler(
       MessageHandler(
           filters.TEXT & ~filters.COMMAND & filters.ChatType.PRIVATE,
           receive_questions
       )
   )
   app.run_webhook(
       listen="0.0.0.0",
       port=port,
       url_path=token,
       webhook_url=f"{render_url}/{token}"
   )

if __name__ == "__main__":
   main()
has context menu
