import asyncio

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

from config import BOT_TOKEN, RAW_GROUP_ID, MANAGEMENT_GROUP_ID

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


def build_order_keyboard(original_chat_id: int, original_message_id: int) -> InlineKeyboardMarkup:
    # link direto para a mensagem original
    # funciona no formato t.me/c/... para supergrupos/canais privados onde vocês tenham acesso
    internal_chat_id = str(original_chat_id).replace("-100", "")
    original_link = f"https://t.me/c/{internal_chat_id}/{original_message_id}"

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="✅ Done", callback_data="status:done"),
                InlineKeyboardButton(text="🔄 In Process", callback_data="status:in_process"),
            ],
            [
                InlineKeyboardButton(text="⏳ Waiting", callback_data="status:waiting"),
                InlineKeyboardButton(text="❌ Failed", callback_data="status:failed"),
            ],
            [
                InlineKeyboardButton(text="📝 Add Note", callback_data="action:add_note"),
                InlineKeyboardButton(text="🌐 Add Proxy", callback_data="action:add_proxy"),
            ],
            [
                InlineKeyboardButton(text="🔗 Open Original", url=original_link),
            ],
        ]
    )


@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer("Bot is running.")


@dp.message(F.chat.id == RAW_GROUP_ID)
async def forward_new_order(message: Message):
    # ignora mensagens de serviço
    if not message.text and not message.caption:
        return

    # copia a mensagem original para o grupo de gestão
    copied_message = await bot.copy_message(
        chat_id=MANAGEMENT_GROUP_ID,
        from_chat_id=RAW_GROUP_ID,
        message_id=message.message_id,
    )

    # envia painel de controlo por baixo
    keyboard = build_order_keyboard(message.chat.id, message.message_id)

    await bot.send_message(
        chat_id=MANAGEMENT_GROUP_ID,
        text=(
            "📦 Order Control Panel\n\n"
            "Status: New\n"
            "Proxy: -\n"
            "Notes: -"
        ),
        reply_to_message_id=copied_message.message_id,
        reply_markup=keyboard,
    )


@dp.callback_query(F.data.startswith("status:"))
async def handle_status(callback: CallbackQuery):
    status = callback.data.split(":")[1]

    status_map = {
        "done": "✅ Done",
        "in_process": "🔄 In Process",
        "waiting": "⏳ Waiting",
        "failed": "❌ Failed",
    }

    current_text = callback.message.text or ""
    lines = current_text.split("\n")

    new_lines = []
    status_updated = False

    for line in lines:
        if line.startswith("Status:"):
            new_lines.append(f"Status: {status_map.get(status, status)}")
            status_updated = True
        else:
            new_lines.append(line)

    if not status_updated:
        new_lines.insert(0, f"Status: {status_map.get(status, status)}")

    await callback.message.edit_text(
        "\n".join(new_lines),
        reply_markup=callback.message.reply_markup,
    )
    await callback.answer("Status updated.")


@dp.callback_query(F.data == "action:add_note")
async def handle_add_note(callback: CallbackQuery):
    await callback.answer("Add Note pressed. Vamos ligar isto no próximo passo.", show_alert=True)


@dp.callback_query(F.data == "action:add_proxy")
async def handle_add_proxy(callback: CallbackQuery):
    await callback.answer("Add Proxy pressed. Vamos ligar isto no próximo passo.", show_alert=True)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
