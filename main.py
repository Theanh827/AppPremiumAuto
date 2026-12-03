import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.environ["BOT_TOKEN"]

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
        "🛒 Mua Premium": "Danh sách sản phẩm đang được cập nhật.",
        "💳 Nạp tiền": "Chưa kết nối thanh toán.",
        "💰 Số dư": "Chưa kích hoạt ví khách hàng.",
        "📦 Đơn hàng": "Chưa kích hoạt hệ thống đơn hàng.",
        "☎️ Hỗ trợ": "Thông tin Admin đang được cập nhật."
    }

    await update.message.reply_text(
        messages.get(
            update.message.text,
            "Vui lòng chọn chức năng trong menu."
        )
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, menu)
)

app.run_polling()
