import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.environ.get("TOKEN")
OWNER_USERNAME = "@SNARMYOFFICIAL01"
UPI_ID = "paytm.s28h7y9@pty"
UPI_NAME = "Sanoj Kumar"

def main_menu():
    return [
        [InlineKeyboardButton("📈 Instagram Growth", callback_data="insta")],
        [InlineKeyboardButton("🔍 SEO Service", callback_data="seo")],
        [InlineKeyboardButton("▶️ YouTube Growth", callback_data="youtube")],
        [InlineKeyboardButton("🌐 Website Banwana Hai", callback_data="website")],
        [InlineKeyboardButton("💬 Owner Se Baat Karni Hai", callback_data="owner")],
    ]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Namaste! 🙏 Main EARNING ZONE Bot hu.\n\nAapko kaunsi service chahiye? Neeche se select karo:",
        reply_markup=InlineKeyboardMarkup(main_menu())
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "back":
        await query.edit_message_text(
            "Namaste! 🙏 Main EARNING ZONE Bot hu.\n\nAapko kaunsi service chahiye? Neeche se select karo:",
            reply_markup=InlineKeyboardMarkup(main_menu())
        )
        return

    if data == "owner":
        text = f"💬 Owner se baat karne ke liye message karo, wo jald reply karenge.\n\nOwner: {OWNER_USERNAME}\n\nPayment ke baad Screenshot yahi bhejo."
        keyboard = [[InlineKeyboardButton("🔙 Back to Menu", callback_data="back")]]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard))
        return

    if data == "pay":
        text = f"💳 Payment Details\n\nUPI ID: {UPI_ID}\nName: {UPI_NAME}\n\n1. Is UPI pe payment karo\n2. Screenshot le lo\n3. Screenshot Owner ko bhejo: {OWNER_USERNAME}\n\nPayment ke baad order confirm ho jayega ✅"
        keyboard = [
            [InlineKeyboardButton("💬 Screenshot Owner ko Bhejo", url=f"https://t.me/{OWNER_USERNAME[1:]}")],
            [InlineKeyboardButton("🔙 Back to Menu", callback_data="back")]
        ]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard))
        return

    if data == "insta":
        text = "📈 Instagram Growth\n\n- 1000 Real Followers - ₹999\n- 1 Month Management - ₹2999\n\nOrder karne ke liye Pay karo 👇"
    elif data == "seo":
        text = "🔍 SEO Service\n\n- Website SEO - ₹1499 / month\n- Google Ranking + Keywords\n\nOrder karne ke liye Pay karo 👇"
    elif data == "youtube":
        text = "▶️ YouTube Growth\n\n- 1000 Subscribers - ₹1299\n- 4000 Watch Hours - ₹3499\n- Monetization Help\n\nOrder karne ke liye Pay karo 👇"
    elif data == "website":
        text = "🌐 Website Banwana Hai\n\n- Business Website - ₹2999 se shuru\n- E-Commerce Website - ₹7999 se shuru\n- Fast Delivery + Support\n\nOrder karne ke liye Pay karo 👇"
    else:
        text = "Kuch galat ho gaya, /start dobara bhejo."

    keyboard = [
        [InlineKeyboardButton("💳 Pay Now", callback_data="pay")],
        [InlineKeyboardButton("💬 Owner Se Baat Karni Hai", callback_data="owner")],
        [InlineKeyboardButton("🔙 Back to Menu", callback_data="back")]
    ]
    await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard))

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_handler))

if __name__ == "__main__":
    import asyncio
    asyncio.set_event_loop(asyncio.new_event_loop())
    print("Bot is running...")
    app.run_polling()
