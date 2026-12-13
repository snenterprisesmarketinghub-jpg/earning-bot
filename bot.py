import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.environ.get("TOKEN")
# Apna username yaha dal de, jaise @Rohit123
OWNER_USERNAME = "@SNARMYOFFICIAL01"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📈 Instagram Growth", callback_data="insta")],
        [InlineKeyboardButton("🔍 SEO Service", callback_data="seo")],
        [InlineKeyboardButton("▶️ YouTube Growth", callback_data="youtube")],
        [InlineKeyboardButton("🌐 Website Banwana Hai", callback_data="website")],
        [InlineKeyboardButton("💬 Owner Se Baat Karni Hai", callback_data="owner")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Namaste! 🙏 Main EARNING ZONE Bot hu.\n\nAapko kaunsi service chahiye? Neeche se select karo:",
        reply_markup=reply_markup
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "insta":
        text = "📈 Instagram Growth\n\n- 1000 Real Followers - ₹999\n- 1 Month Management - ₹2999\n\nOrder ke liye Owner se baat karo 👇"
    elif data == "seo":
        text = "🔍 SEO Service\n\n- Website SEO - ₹1499 / month\n- Google Ranking + Keywords\n\nOrder ke liye Owner se baat karo 👇"
    elif data == "youtube":
        text = "▶️ YouTube Growth\n\n- 1000 Subscribers - ₹1299\n- 4000 Watch Hours - ₹3499\n- Monetization Help\n\nOrder ke liye Owner se baat karo 👇"
    elif data == "website":
        text = "🌐 Website Banwana Hai\n\n- Business Website - ₹2999 se shuru\n- E-Commerce Website - ₹7999 se shuru\n- Fast Delivery + Support\n\nOrder ke liye Owner se baat karo 👇"
    elif data == "owner":
        text = f"💬 Owner se baat karne ke liye message karo, wo jald reply karenge.\n\nOwner: {OWNER_USERNAME}"
    else:
        text = "Kuch galat ho gaya, /start dobara bhejo."

    keyboard = [[InlineKeyboardButton("🔙 Back to Menu", callback_data="back")],
                [InlineKeyboardButton("💬 Owner Se Baat Karni Hai", callback_data="owner")]]
    await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard))

    if data == "back":
        await start_from_query(query)

async def start_from_query(query):
    keyboard = [
        [InlineKeyboardButton("📈 Instagram Growth", callback_data="insta")],
        [InlineKeyboardButton("🔍 SEO Service", callback_data="seo")],
        [InlineKeyboardButton("▶️ YouTube Growth", callback_data="youtube")],
        [InlineKeyboardButton("🌐 Website Banwana Hai", callback_data="website")],
        [InlineKeyboardButton("💬 Owner Se Baat Karni Hai", callback_data="owner")],
    ]
    await query.edit_message_text(
        "Namaste! 🙏 Main EARNING ZONE Bot hu.\n\nAapko kaunsi service chahiye? Neeche se select karo:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    print("Bot is running...")
    app.run_polling()
