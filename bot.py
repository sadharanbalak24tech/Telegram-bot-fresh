import os
import yt_dlp
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

# Get your Telegram bot token from environment variable
TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise ValueError("BOT_TOKEN environment variable not found!")

# yt-dlp options to download best quality video
ydl_opts = {
    'outtmpl': 'video.mp4',
    'format': 'bestvideo+bestaudio/best',
}

# Function to handle incoming messages
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    try:
        # Download the video
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([text])

        # Send video to the user
        await update.message.reply_video(video=open("video.mp4", "rb"))

        # Delete the file after sending
        os.remove("video.mp4")

    except Exception as e:
        await update.message.reply_text(f"Failed to download video.\nError: {e}")

# Create the Telegram bot application
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("Bot is running...")
app.run_polling()
