from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from rag import generate_answer

BOT_TOKEN = "7506989695:AAHfTbomo2iA_G7DuEII9YlYv3zXN_MpqfI"

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("""
/ask <question> - Ask knowledge base
/help - Show this help
""")

async def ask_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = " ".join(context.args)
    if not query:
        await update.message.reply_text("Ask something after /ask")
        return

    answer, source = generate_answer(query)

    final = f"""✅ Answer:
{answer}

📄 Source:
{source[:500]}
"""
    await update.message.reply_text(final)

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("help", help_cmd))
app.add_handler(CommandHandler("ask", ask_cmd))

app.run_polling()
