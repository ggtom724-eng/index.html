import os
import json
import logging
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlencode
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
    BotCommand,
    MenuButtonWebApp,
)
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID", "").strip()
WEB_APP_URL = os.getenv("WEB_APP_URL", "https://ggtom724-eng.github.io/index.html").strip()
TELEBIRR_PHONE = "0992357222"


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, format: str, *args) -> None:
        return


def start_health_server() -> None:
    port = int(os.getenv("PORT", "10000"))
    server = ThreadingHTTPServer(("0.0.0.0", port), HealthHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    logger.info("Health server listening on port %s", port)


def build_webapp_url(params: dict | None = None) -> str:
    if not params:
        return WEB_APP_URL
    sep = "&" if "?" in WEB_APP_URL else "?"
    return f"{WEB_APP_URL}{sep}{urlencode(params)}"


def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "🎮 Play Amigos Bingo (10 ETB)",
                    web_app=WebAppInfo(url=build_webapp_url({"stake": "10"})),
                )
            ],
            [
                InlineKeyboardButton(
                    "20 ETB",
                    web_app=WebAppInfo(url=build_webapp_url({"stake": "20"})),
                ),
                InlineKeyboardButton(
                    "50 ETB",
                    web_app=WebAppInfo(url=build_webapp_url({"stake": "50"})),
                ),
                InlineKeyboardButton(
                    "100 ETB",
                    web_app=WebAppInfo(url=build_webapp_url({"stake": "100"})),
                ),
            ],
            [
                InlineKeyboardButton(
                    "🆓 Free Demo Mode",
                    web_app=WebAppInfo(url=build_webapp_url({"stake": "demo"})),
                )
            ],
            [
                InlineKeyboardButton("💳 Deposit (Telebirr)", callback_data="deposit_help"),
                InlineKeyboardButton("ℹ️ Help / መመሪያ", callback_data="help_info"),
            ],
        ]
    )


async def post_init(application: Application) -> None:
    commands = [
        BotCommand("start", "Start Amigos Bingo / ጨዋታ ጀምር"),
        BotCommand("play", "Open Bingo Lobby / ቢንጎ ክፈት"),
        BotCommand("deposit", "Deposit via Telebirr / ገንዘብ አስገባ"),
        BotCommand("help", "Help & Instructions / መመሪያ"),
    ]
    await application.bot.set_my_commands(commands)
    try:
        await application.bot.set_chat_menu_button(
            menu_button=MenuButtonWebApp(
                text="Play Bingo",
                web_app=WebAppInfo(url=WEB_APP_URL),
            )
        )
    except Exception as e:
        logger.warning("Could not set chat menu button: %s", e)


async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    name = user.first_name if user else "Player"
    text = (
        f"👋 እንኳን ደህና መጡ {name} ወደ **Amigos Bingo**!\n"
        f"Welcome to **Amigos Bingo**!\n\n"
        f"🎯 ከ 1–200 ቦርዶችን መርጠው በቀጥታ ይጫወቱ።\n"
        f"💳 በ Telebirr (`{TELEBIRR_PHONE}`) ገንዘብ ለማስገባት `/deposit 50 0992357222` ይላኩ።\n\n"
        f"ከታች ያለውን ቁልፍ ተጭነው ጨዋታውን ይጀምሩ 👇"
    )
    await update.message.reply_text(
        text,
        parse_mode="Markdown",
        reply_markup=main_menu_keyboard(),
    )


async def play_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    stake = context.args[0] if context.args else "10"
    kb = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    f"🚀 Open Amigos Bingo ({stake} ETB)",
                    web_app=WebAppInfo(url=build_webapp_url({"stake": stake})),
                )
            ]
        ]
    )
    await update.message.reply_text(
        "ጨዋታውን ለመክፈት ከታች ይጫኑ / Tap below to open Amigos Bingo:",
        reply_markup=kb,
    )


async def deposit_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    if not context.args:
        await update.message.reply_text(
            f"💳 **Telebirr Deposit / ገንዘብ ማስገቢያ**\n\n"
            f"ወደ Telebirr ቁጥር `{TELEBIRR_PHONE}` ካስገቡ በኋላ እንደዚህ ይላኩ:\n"
            f"`/deposit <መጠን> <ስልክ_ወይም_Ref>`\n\n"
            f"ምሳሌ / Example:\n"
            f"`/deposit 50 {TELEBIRR_PHONE}`",
            parse_mode="Markdown",
        )
        return

    try:
        amount = float(context.args[0])
        if amount <= 0:
            raise ValueError("Invalid amount")
    except ValueError:
        await update.message.reply_text(
            "⚠️ ትክክለኛ የብር መጠን ያስገቡ። ምሳሌ: `/deposit 50 0992357222`",
            parse_mode="Markdown",
        )
        return

    ref_or_phone = context.args[1] if len(context.args) > 1 else TELEBIRR_PHONE
    deposit_url = build_webapp_url(
        {
            "telebirr_amount": f"{amount:.2f}",
            "telebirr_phone": TELEBIRR_PHONE,
            "ref": ref_or_phone,
        }
    )

    kb = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    f"✅ Credit {amount:.2f} ETB & Open Game",
                    web_app=WebAppInfo(url=deposit_url),
                )
            ]
        ]
    )

    await update.message.reply_text(
        f"✅ **የዲፖዚት ጥያቄ ተመዝግቧል / Deposit Logged**\n\n"
        f"• መጠን / Amount: **{amount:.2f} ETB**\n"
        f"• ተቀባይ / Receiver: `{TELEBIRR_PHONE}`\n"
        f"• መለያ / Ref: `{ref_or_phone}`\n\n"
        f"ወደ ዋሌትዎ ለመጨመር ከታች ያለውን ቁልፍ ይጫኑ 👇",
        parse_mode="Markdown",
        reply_markup=kb,
    )

    if ADMIN_CHAT_ID:
        try:
            sender_info = f"{user.full_name} (@{user.username or 'no_username'}, ID: {user.id})"
            await context.bot.send_message(
                chat_id=int(ADMIN_CHAT_ID),
                text=(
                    f"🔔 **New Telebirr Deposit Request**\n"
                    f"User: {sender_info}\n"
                    f"Amount: {amount:.2f} ETB\n"
                    f"Receiver: {TELEBIRR_PHONE}\n"
                    f"Ref/Phone: {ref_or_phone}"
                ),
                parse_mode="Markdown",
            )
        except Exception as e:
            logger.error("Failed to notify admin: %s", e)


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        f"ℹ️ **Amigos Bingo መመሪያ / Help**\n\n"
        f"• `/start` - ዋናውን ሜኑ ለመክፈት\n"
        f"• `/play` - ጨዋታውን በቀጥታ ለመክፈት\n"
        f"• `/deposit 50 {TELEBIRR_PHONE}` - በ Telebirr ገንዘብ ለማስገባት\n\n"
        f"🏆 አሸናፊዎች በፍጥነት ቅደም ተከተል (#1, #2, #3) ሽልማቱን ይከፋፈላሉ።",
        parse_mode="Markdown",
        reply_markup=main_menu_keyboard(),
    )


async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    if query.data == "deposit_help":
        await query.message.reply_text(
            f"💳 ወደ Telebirr `{TELEBIRR_PHONE}` ካስገቡ በኋላ ይህን ትእዛዝ ይላኩ:\n"
            f"`/deposit 50 {TELEBIRR_PHONE}`",
            parse_mode="Markdown",
        )
    elif query.data == "help_info":
        await query.message.reply_text(
            "🎯 ከ 1–200 ቦርድ ይምረጡ፣ ቁጥሮች ሲጠሩ BINGO ሲሞላ BINGO! የሚለውን ቁልፍ ይጫኑ።",
            reply_markup=main_menu_keyboard(),
        )


async def web_app_data_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.message.web_app_data:
        return
    raw_data = update.message.web_app_data.data
    try:
        payload = json.loads(raw_data)
    except Exception:
        payload = {"raw": raw_data}

    if payload.get("action") == "bingo_winners":
        winners = payload.get("winners", [])
        game_id = payload.get("game", "AB0101")
        lines = [f"🏆 **Amigos Bingo ({game_id}) Winners:**"]
        for idx, w in enumerate(winners, start=1):
            lines.append(
                f"#{idx} {w.get('name')} | Board #{w.get('boardNo')} ({w.get('speedSec')}s) | {w.get('derashWon')} ETB"
            )
        summary = "\n".join(lines) if len(lines) > 1 else "Round finished."
        await update.message.reply_text(summary, parse_mode="Markdown")

        if ADMIN_CHAT_ID:
            try:
                await context.bot.send_message(
                    chat_id=int(ADMIN_CHAT_ID),
                    text=summary,
                    parse_mode="Markdown",
                )
            except Exception as e:
                logger.error("Failed to send winners to admin: %s", e)


def main() -> None:
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN environment variable is missing!")

    start_health_server()

    app = Application.builder().token(BOT_TOKEN).post_init(post_init).build()

    app.add_handler(CommandHandler("start", start_cmd))
    app.add_handler(CommandHandler("play", play_cmd))
    app.add_handler(CommandHandler("deposit", deposit_cmd))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CallbackQueryHandler(callback_handler))
    app.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, web_app_data_handler))

    logger.info("Amigos Bingo bot is running...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
