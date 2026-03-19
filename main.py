import asyncio

from aiogram import Bot, Dispatcher
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.filters import CommandStart

from config import BOT_TOKEN

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

SUPPORT = "@jokerrefundss"

# ================== STORES ==================

STORES = {
    # HOT
    "amazon": {
        "name": "📦 Amazon",
        "category": "hot",
        "info": "WORLDWIDE, 20K LIMIT, 1-5 DAYS, 3-5 PRODUCTS MAX ON SAME ORDER, ONLY SHIPPED PRODUCT BY AMZ"
    },
    "apple": {
        "name": "🍏 Apple",
        "category": "hot",
        "info": "USA, CA, UK, EU , 5K LIMIT, 1 ITEM ONLY AGED ACCOUNT NEEDED, ONLY FREE DELIVERY AND AVAILABLE DOUBLE & TRIPLE DIPS AND REFUND"
    },
    "farfetch": {
        "name": "🛍️ Farfetch",
        "category": "hot",
        "info": "USA, CA, UK, EU, 1K LIMIT, 1 ITEM ONLY, 5-10 DAYS, FRESH ACCOUNT AVAILABLE"
    },
    "samsung": {
        "name": "📱 Samsung",
        "category": "hot",
        "info": "3-7 days (1.5k$ & 3 items limit) - WORLDWIDE, FRESH ACCOUNT AVAILABLE"
    },
    "bestbuy": {
        "name": "🖥️ Best Buy",
        "category": "hot",
        "info": "(CA, US) - (1500$ & 3 items, 21 days) FRESH ACCOUNT AVAILABLE"
    },
    "zalando": {
        "name": "👟 Zalando",
        "category": "hot",
        "info": "(EU,UK) – (1000$ & 20 items, 28 days) FRESH ACCOUNT AVAILABLE"
    },

    # FASHION
    "stussy": {
        "name": "👕 Stussy",
        "category": "fashion",
        "info": "(EU,US) - (1500$ & 5 items, 14 days) FRESH ACCOUNT AVAILABLE"
    },
    "carhartt": {
        "name": "🧥 Carhartt",
        "category": "fashion",
        "info": "(CA, DE, EU, UK, US, WW) -  (2500$ & 20 items, 14 days) FRESH ACCOUNT AVAILABLE"
    },
    "tnf": {
        "name": "🏔️ The North Face",
        "category": "fashion",
        "info": "(CA, EU, US) - (2000$ & 10 items, 7 days) FRESH ACCOUNT AVAILABLE"
    },
    "uniqlo": {
        "name": "👔 Uniqlo",
        "category": "fashion",
        "info": "WORLDWIDE (1k$ & 10 items limit) FRESH ACCOUNT AVAILABLE"
    },
    "gap": {
        "name": "🛒 Gap",
        "category": "fashion",
        "info": "WORLDWIDE (1k$ & 20 items limit) FRESH ACCOUNT AVAILABLE"
    },
    "banana_republic": {
        "name": "👖 Banana Republic",
        "category": "fashion",
        "info": "WORLDWIDE (1k$ & 20 items limit) FRESH ACCOUNT AVAILABLE"
    },

    # TECH
    "lg": {
        "name": "📺 LG",
        "category": "tech",
        "info": "(EU,UK,US) – (1500$ & 1 item, 21 days) - Up to 30 inches - FRESH ACCOUNT AVAILABLE"
    },
    "hp": {
        "name": "💻 HP",
        "category": "tech",
        "info": "(CA,EU,UK,US,WW) – (2000$ & 1 item, 7 days) FRESH ACCOUNT AVAILABLE"
    },
    "logitech": {
        "name": "⌨️ Logitech",
        "category": "tech",
        "info": "(EU,US) – (2000$ & 5 items, 14 days) FRESH ACCOUNT AVAILABLE"
    },
    "gopro": {
        "name": "📷 GoPro",
        "category": "tech",
        "info": "(EU,US) – (1500$ & 3 items, 21 days) FRESH ACCOUNT AVAILABLE"
    },
    "razer": {
        "name": "🎮 Razer",
        "category": "tech",
        "info": "(CA, US) - (2500$ & 2 items, 21 days) FRESH ACCOUNT AVAILABLE"
    },

    # LUXURY
    "louis_vuitton": {
        "name": "👜 Louis Vuitton",
        "category": "luxury",
        "info": "WORLDWIDE (5k$ & 3 items limit) - 1 MONTH - FRESH ACCOUNT AVAILABLE"
    },
    "prada": {
        "name": "✨ Prada",
        "category": "luxury",
        "info": "WORLDWIDE (5k$ & 1 item limit) - 1 MONTH - FRESH ACCOUNT AVAILABLE"
    },
    "burberry": {
        "name": "🧣 Burberry",
        "category": "luxury",
        "info": "(US) –  (1000$ & 3 items limit, 21 days timeframe) FRESH ACCOUNT AVAILABLE"
    },
    "versace": {
        "name": "👑 Versace",
        "category": "luxury",
        "info": "(EU,US) – (2000$ & 5 items, 14 days) FRESH ACCOUNT AVAILABLE"
    },
    "rimowa": {
        "name": "🧳 Rimowa",
        "category": "luxury",
        "info": "(CA,EU,UK,US) –  (2500$ & 5 items, 28 days) FRESH ACCOUNT AVAILABLE"
    },

    # FITNESS
    "gymshark": {
        "name": "🏋️ Gymshark",
        "category": "fitness",
        "info": "WORLDWIDE (1k$ & 20 items limit) FRESH ACCOUNT AVAILABLE"
    },
    "rogue_fitness": {
        "name": "🏋️‍♂️ Rogue Fitness",
        "category": "fitness",
        "info": "(US) – (1000$ & 10 items limit, 21 days timeframe) FRESH ACCOUNT AVAILABLE"
    },
    "yeti": {
        "name": "🧊 Yeti",
        "category": "fitness",
        "info": "(CA, US) - (2000$ & 5 items, 21 days) FRESH ACCOUNT AVAILABLE"
    },
    "vitamix": {
        "name": "🥤 Vitamix",
        "category": "fitness",
        "info": "(US) – (1000$ & 5 items limit, 21 days timeframe) FRESH ACCOUNT AVAILABLE"
    },

    # OTHER
    "custom_store": {
        "name": "➕ Other Store / Custom Store",
        "category": "other",
        "info": (
            "Need a different store?\n\n"
            "Please contact support to check availability.\n\n"
            f"Support: {SUPPORT}"
        )
    }
}

# ================== MENUS ==================

def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📦 View Storelist", callback_data="storelist")],
        [InlineKeyboardButton(text="💬 Support", url=f"https://t.me/{SUPPORT.replace('@', '')}")]
    ])


def categories_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔥 Hot Stores", callback_data="cat_hot")],
        [InlineKeyboardButton(text="👕 Fashion", callback_data="cat_fashion")],
        [InlineKeyboardButton(text="💻 Tech", callback_data="cat_tech")],
        [InlineKeyboardButton(text="💎 Luxury", callback_data="cat_luxury")],
        [InlineKeyboardButton(text="🏋️ Fitness", callback_data="cat_fitness")],
        [InlineKeyboardButton(text="➕ Other Store", callback_data="cat_other")],
        [InlineKeyboardButton(text="⬅️ Back", callback_data="back_main")]
    ])


def stores_menu(category):
    buttons = []

    for key, store in STORES.items():
        if store["category"] == category:
            buttons.append([
                InlineKeyboardButton(
                    text=store["name"],
                    callback_data=f"store_{key}"
                )
            ])

    buttons.append([InlineKeyboardButton(text="⬅️ Back", callback_data="storelist")])

    return InlineKeyboardMarkup(inline_keyboard=buttons)

# ================== START ==================

@dp.message(CommandStart())
async def start(message: Message):
    text = (
        "📦 Storelist Access\n\n"
        "Browse available stores and check the details for each one.\n\n"
        "Select an option below to continue.\n\n"
        f"Need help? Contact support: {SUPPORT}"
    )
    await message.answer(text, reply_markup=main_menu())

# ================== CALLBACKS ==================

@dp.callback_query()
async def callbacks(callback: CallbackQuery):
    data = callback.data

    if data == "storelist":
        await callback.message.edit_text(
            "📦 Select a category:",
            reply_markup=categories_menu()
        )

    elif data == "back_main":
        await callback.message.edit_text(
            "📦 Storelist Access\n\n"
            "Browse available stores and check the details for each one.\n\n"
            f"Need help? Contact support: {SUPPORT}",
            reply_markup=main_menu()
        )

    elif data == "cat_hot":
        await callback.message.edit_text(
            "🔥 Hot Stores",
            reply_markup=stores_menu("hot")
        )

    elif data == "cat_fashion":
        await callback.message.edit_text(
            "👕 Fashion",
            reply_markup=stores_menu("fashion")
        )

    elif data == "cat_tech":
        await callback.message.edit_text(
            "💻 Tech",
            reply_markup=stores_menu("tech")
        )

    elif data == "cat_luxury":
        await callback.message.edit_text(
            "💎 Luxury",
            reply_markup=stores_menu("luxury")
        )

    elif data == "cat_fitness":
        await callback.message.edit_text(
            "🏋️ Fitness",
            reply_markup=stores_menu("fitness")
        )

    elif data == "cat_other":
        await callback.message.edit_text(
            "➕ Other Store / Custom Store",
            reply_markup=stores_menu("other")
        )

    elif data.startswith("store_"):
        store_key = data.replace("store_", "")
        store = STORES.get(store_key)

        if store:
            await callback.message.edit_text(
                f"{store['name']}\n\n"
                f"{store['info']}\n\n"
                f"💬 Need pricing or help?\n"
                f"Contact support: {SUPPORT}",
                reply_markup=stores_menu(store["category"])
            )

# ================== RUN ==================

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
