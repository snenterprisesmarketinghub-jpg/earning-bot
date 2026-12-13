from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

TOKEN = "9236405388:AAE3ot9Jbu61XhNbTrV0sKv5ZY_Zj7kV2as"
OWNER_ID = 9047910985

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📈 Instagram Growth", callback_data='insta')],
        [InlineKeyboardButton("🔍 SEO Service", callback_data='seo')],
        [InlineKeyboardButton("▶️ YouTube Growth", callback_data='youtube')],
        [InlineKeyboardButton("🌐 Website Banwana Hai", callback_data='website')],
        [InlineKeyboardButton("💬 Owner Se Baat Karni Hai", callback_data='owner')],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Namaste! 🙏 Main EARNING ZONE Bot hu.\n\nAapko kaunsi service chahiye? Neeche se select karo:",
        reply_markup=reply_markup
    )

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == 'insta':
        text = "📈 *Instagram Growth*\n\n- 1000 Real Followers - ₹999\n- 1 Month Management - ₹2999\n\nOrder ke liye Owner se baat karo."
    elif query.data == 'seo':
        text = "🔍 *SEO Service*\n\n- Website SEO - ₹4999 / Month\n- Google Top Ranking"
    elif query.data == 'youtube':
        text = "▶️ *YouTube Growth*\n\n- 1000 Subscribers - ₹1499\n- 4000 Watch Hours - ₹3999"
    elif query.data == 'website':
        text = "🌐 *Website*\n\n- Business Website - ₹4999 se shuru\n- E-commerce Website - ₹9999 se shuru"
    else:
        text = "💬 Owner se baat karne ke liye yaha apna naam aur kaam likh ke bhejo, wo jald reply karenge."
    await query.edit_message_text(text=text, parse_mode='Markdown')

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    text = f"📩 Naya Message Aaya!\n\nNaam: {user.first_name}\nUsername: @{user.username}\nID: {user.id}\n\nMessage: {update.message.text}"
    await context.bot.send_message(chat_id=OWNER_ID, text=text)
    await update.message.reply_text("Aapka message Owner ko bhej diya gaya hai! ✅\nOwner jald aapse contact karenge.")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_click))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, auto_reply))
app.run_polling()
print("Bot Chal Gaya!")
