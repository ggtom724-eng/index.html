import os
from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
    Update,
    WebAppInfo,
)
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
WEB_APP_URL = "https://ggtom724-eng.github.io/index.html/"
BOT_USERNAME = "Amigosbingo_bot"

USER_BALANCES: dict[int, float] = {}
REGISTERED_USERS: set[int] = set()


def get_balance(user_id: int) -> float:
    return USER_BALANCES.get(user_id, 0.0)


def main_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton(text="🎮 Play Bingo / ቢንጎ ይጫወቱ", web_app=WebAppInfo(url=WEB_APP_URL))],
        [KeyboardButton(text="/balance"), KeyboardButton(text="/deposit")],
        [KeyboardButton(text="/withdraw"), KeyboardButton(text="/invite")],
        [KeyboardButton(text="/instruction"), KeyboardButton(text="/support")],
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def play_inline_keyboard(label: str = "🎮 Open Amigos Bingo / ቢንጎ ክፈት") -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [[InlineKeyboardButton(text=label, web_app=WebAppInfo(url=WEB_APP_URL))]]
    )


async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    name = user.first_name if user and user.first_name else "Player"
    text = (
        f"🎱 እንኳዕ ብደሓን መጻእካ / እንኳን ደህና መጡ / Welcome to <b>Amigos Bingo</b>, <b>{name}</b>!\n\n"
        "ከታች ያለውን ቁልፍ ይጫኑ ወይም ከሜኑ ትእዛዛት ይጠቀሙ።\n"
        "Tap the button below or use any command from the menu to get started."
    )
    await update.message.reply_text(text, parse_mode="HTML", reply_markup=main_keyboard())


async def play_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "🎮 <b>Amigos Bingo</b> ይክፈቱ / Launch <b>Amigos Bingo</b>:",
        parse_mode="HTML",
        reply_markup=play_inline_keyboard("🎮 Play Amigos Bingo / ቢንጎ ይጫወቱ"),
    )


async def register_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    REGISTERED_USERS.add(user_id)
    USER_BALANCES.setdefault(user_id, 0.0)
    await update.message.reply_text(
        f"✅ መለያ ተመዝግቧል / Account registered!\nUser ID: <code>{user_id}</code>",
        parse_mode="HTML",
    )


async def balance_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    bal = get_balance(user_id)
    await update.message.reply_text(
        f"💰 <b>ሂሳብ / Account Balance</b>\n"
        f"ያለዎት ሂሳብ / Current balance: <b>{bal:.2f} ETB</b>",
        parse_mode="HTML",
        reply_markup=play_inline_keyboard("🎮 Open Game / ጨዋታ ክፈት"),
    )


async def deposit_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    await update.message.reply_text(
        "📥 <b>ገንዘብ ማስገቢያ / Deposit Funds</b>\n\n"
        "ገንዘብ ሲልኩ የእርስዎን User ID ያካትቱ።\n"
        "Send funds via your payment method and include your User ID:\n"
        f"User ID: <code>{user_id}</code>",
        parse_mode="HTML",
        reply_markup=play_inline_keyboard("📥 Deposit in Mini App / በመተግበሪያ ያስገቡ"),
    )


async def withdraw_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    bal = get_balance(user_id)
    await update.message.reply_text(
        f"📤 <b>ገንዘብ ማውጫ / Withdraw Funds</b>\n"
        f"ያለዎት ሂሳብ / Available balance: <b>{bal:.2f} ETB</b>\n"
        "ለእርዳታ ድጋፍን ያነጋግሩ / Contact support if you need help.",
        parse_mode="HTML",
    )


async def transfer_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "🔁 <b>ገንዘብ ማስተላለፊያ / Transfer Funds</b>\n"
        "አጠቃቀም / Usage: <code>/transfer &lt;user_id&gt; &lt;amount&gt;</code>",
        parse_mode="HTML",
    )


async def invite_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    link = f"https://t.me/{BOT_USERNAME}?start=ref_{user_id}"
    await update.message.reply_text(
        f"👥 <b>ጓደኞች ይጋብዙ / Invite Your Friends</b>\n"
        f"የግብዣ ሊንክ / Share your referral link:\n{link}",
        parse_mode="HTML",
        disable_web_page_preview=True,
    )


async def game_history_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "📜 <b>የጨዋታ ታሪክ / Game History</b>\n"
        "ምንም የተመዘገበ ጨዋታ የለም / No recent games recorded yet.",
        parse_mode="HTML",
    )


async def check_transaction_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "🧾 <b>የክፍያ ታሪክ / Transaction History</b>\n"
        "ምንም የቅርብ ጊዜ ግብይት የለም / No recent transactions found.",
        parse_mode="HTML",
    )


async def instruction_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "📖 <b>የጨዋታ መመሪያ / Game Instructions</b>\n"
        "1. ቢንጎ ይክፈቱ እና ቦርድ ይምረጡ / Open Amigos Bingo and choose your board(s).\n"
        "2. Start Now ይጫኑ እና የሚጠሩ ቁጥሮችን ይከታተሉ / Tap Start Now and follow called numbers.\n"
        "3. አሸናፊ ቅርጽ ሲያሟሉ ሽልማት ያግኙ / Complete a winning pattern to claim your prize.",
        parse_mode="HTML",
        reply_markup=play_inline_keyboard(),
    )


async def support_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "🎧 <b>ድጋፍ / Contact Support</b>\n"
        "እርዳታ ከፈለጉ ድጋፍን ያነጋግሩ ወይም /start ይጠቀሙ።\n"
        "Need help? Reach out to support or use /start to reload the bot.",
        parse_mode="HTML",
    )


def main() -> None:
    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        raise ValueError("Please set BOT_TOKEN in your environment or code.")

    app = Application.builder().token(BOT_TOKEN).build()

    commands = [
        ("start", start_cmd),
        ("play", play_cmd),
        ("register", register_cmd),
        ("balance", balance_cmd),
        ("deposit", deposit_cmd),
        ("withdraw", withdraw_cmd),
        ("transfer", transfer_cmd),
        ("invite", invite_cmd),
        ("game_history", game_history_cmd),
        ("check_transaction", check_transaction_cmd),
        ("instruction", instruction_cmd),
        ("support", support_cmd),
    ]

    for cmd_name, handler in commands:
        app.add_handler(CommandHandler(cmd_name, handler))

    print("Amigos Bingo bot is running...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
