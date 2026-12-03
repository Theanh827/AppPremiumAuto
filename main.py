import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.environ["BOT_TOKEN"]

class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is running")

def run_web():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), HealthHandler).serve_forever()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["🛒 Mua Premium", "💳 Nạp tiền"],
        ["💰 Số dư", "📦 Đơn hàng"],
        ["☎️ Hỗ trợ"]
    ]

    await update.message.reply_text(
        "👋 Chào mừng đến AppPremiumAuto!\n\n"
        "🛍 Cửa hàng Premium tự động\n"
        "⚙️ Hệ thống đang chạy thử nghiệm\n\n"
        "Vui lòng chọn chức năng bên dưới.",
        reply_markup=ReplyKeyboardMarkup(
            keyboard, resize_keyboard=True
        )
    )

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    messages = {
        "🛒 Mua Premium": "🛒 Danh sách sản phẩm đang được cập nhật.",
        "💳 Nạp tiền": "💳 Chức năng thanh toán chưa được kích hoạt.",
        "💰 Số dư": "💰 Chức năng số dư đang được phát triển.",
        "📦 Đơn hàng": "📦 Chức năng đơn hàng chưa được kích hoạt.",
        "☎️ Hỗ trợ": "☎️ Thông tin hỗ trợ đang được cập nhật."
    }

    await update.message.reply_text(
        messages.get(
            update.message.text,
            "Vui lòng chọn chức năng hoặc nhập /start."
        )
    )

if __name__ == "__main__":
    threading.Thread(
        target=run_web, daemon=True
    ).start()

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, menu)
    )
    app.run_polling()
