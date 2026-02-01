import logging
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
from telegram.constants import ParseMode

# MUTE ERRORS
logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger(__name__)

# === CONFIG ===
BOT_TOKEN = os.getenv("BOT_TOKEN")  # Render/Replit Secrets
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

PRICES = {
    "netflix": {"price": "$5", "stock": 50},
    "spotify": {"price": "$3", "stock": 100},
    "hulu": {"price": "$4", "stock": 30},
    "amazon": {"price": "$6", "stock": 20},
    "paypal": {"price": "$20", "stock": 10},
    "bank": {"price": "$50", "stock": 5}
}

PAY_LINK = "https://t.me/yourwallet"  # CHANGE THIS

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔥 TAMERART PREMIUM ACCS 🔥\n\n"
        "Send: `netflix` `spotify` `paypal` etc.\n\n"
        "Instant delivery after payment 💰",
        parse_mode=ParseMode.MARKDOWN
    )

async def query_price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    
    for item, data in PRICES.items():
        if item in text:
            stock = "✅ IN STOCK" if data["stock"] > 0 else "❌ OUT OF STOCK"
            kb = [[InlineKeyboardButton("💸 BUY", url=PAY_LINK)]]
            await update.message.reply_text(
                f"**{item.upper()}**\n💰 {data['price']}\n📦 {stock}",
                reply_markup=InlineKeyboardMarkup(kb),
                parse_mode=ParseMode.MARKDOWN
            )
            
            # ADMIN NOTIFY
            try:
                await context.bot.send_message(ADMIN_ID, f"🔔 {item} query from {update.effective_user.id}")
            except:
                pass
            return
    
    await update.message.reply_text("❌ Unknown. Try: netflix, spotify, paypal\n`/start` for menu.")

async def admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return
    await update.message.reply_text("ADMIN OK. Use: `/admin set netflix 7 25`")

def main():
    if not BOT_TOKEN:
        print("❌ NO BOT_TOKEN! Add to Secrets.")
        return
    
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, query_price))
    
    print("🚀 Bot starting...")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
