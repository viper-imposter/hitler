
from aiogram import F, Router, filters, types
from keyboards.snov_reply import snov_tugma

rt = Router()


@rt.message(filters.Command("tugma"))
async def tugma_hand(msg: types.Message):
    await msg.answer("Tanlang:", reply_markup=snov_tugma())


# Oddiy user va botlar
@rt.message(F.users_shared)
async def user_hand(msg: types.Message):
    for user in msg.users_shared.users:
        user_id = user.user_id
        text = (
            f"ID: {user_id}\n"
            f"Ism: {user.first_name or 'Mavjud emas'}\n"
            f"Familya: {user.last_name or 'Mavjud emas'}\n"
            f"Username: @{user.username if user.username else 'Mavjud emas'}"
        )

        if user.photo:
            await msg.answer_photo(
                photo=user.photo[-1].file_id,
                caption=text
            )
        else:
            await msg.answer(f"{text}\nRasm: Mavjud emas")


# Kanal va guruhlar
@rt.message(F.chat_shared)
async def chat_hand(msg: types.Message):
    chat = msg.chat_shared

    text = (
        f"Chat ID: {chat.chat_id}\n"
        f"Chat turi: Kanal yoki guruh"
    )

    if chat.title:
        text += f"\nNomi: {chat.title}"

    if chat.username:
        text += f"\nUsername: @{chat.username}"

    if chat.photo:
        await msg.answer_photo(
            photo=chat.photo[-1].file_id,
            caption=text
        )
    else:
        await msg.answer(f"{text}\nRasm: Mavjud emas")
