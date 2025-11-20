import os
import subprocess
from telegram.ext import Updater, MessageHandler, Filters

BOT_TOKEN = os.getenv("BOT_TOKEN")

def convert_to_mp4(input_path, output_path):
    cmd = [
        "ffmpeg", "-i", input_path,
        "-c", "copy",
        output_path
    ]
    subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

def handle_video(update, context):
    file = update.message.video or update.message.document
    if not file:
        return

    file_id = file.file_id
    new_file = context.bot.get_file(file_id)

    input_path = "input.mkv"
    output_path = "output.mp4"

    new_file.download(input_path)
    convert_to_mp4(input_path, output_path)

    update.message.reply_video(
        video=open(output_path, "rb"),
        caption="Converted to playable MP4 ✔"
    )

def main():
    updater = Updater(BOT_TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(MessageHandler(Filters.video | Filters.document, handle_video))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
