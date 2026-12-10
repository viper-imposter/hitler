# import re
# from aiogram import Router, types, filters
# from aiogram.fsm.context import FSMContext
# from aaaaa.anketa_state import AnketaState
#
# rt = Router()
#
#
# @rt.message(filters.Command("anketa"))
# async def anketa(msg: types.Message, state: FSMContext):
#     await msg.answer("Bizga qanday rangdagi mashina bermoqchisiz?")
#     await state.set_state(AnketaState.rang)
#
#
# @rt.message(AnketaState.rang)
# async def rang(msg: types.Message, state: FSMContext):
#     if not msg.text:
#         await msg.answer("Iltimos, mashina rangini matn ko'rinishida kiriting!")
#         return
#
#     rang_matni = msg.text.strip()
#     # Faqat harflar (lotin/kirill) va probelga ruxsat beramiz
#     if not re.fullmatch(r"[A-Za-zА-Яа-яЁёЎўҚқҒғҲҳ\s-]+", rang_matni):
#         await msg.answer("Iltimos, rang nomini faqat harflar bilan kiriting!")
#         return
#
#     await state.update_data(rang=rang_matni)
#     await msg.answer("Mashina modelini kiriting:")
#     await state.set_state(AnketaState.model)
#
#
# @rt.message(AnketaState.model)
# async def model(msg: types.Message, state: FSMContext):
#     if not msg.text:
#         await msg.answer("Iltimos, mashina modelini matn ko'rinishida kiriting!")
#         return
#
#     model_matni = msg.text.strip()
#     await state.update_data(model=model_matni)
#     data = await state.get_data()
#     rang_nomi = data["rang"]
#
#     await msg.answer(f"Sizning {rang_nomi} {model_matni} narxini kiriting:")
#     await state.set_state(AnketaState.narx)
#
#
# @rt.message(AnketaState.narx)
# async def narx(msg: types.Message, state: FSMContext):
#     if not msg.text:
#         await msg.answer("Iltimos, narxni matn ko'rinishida kiriting!")
#         return
#
#     # "$" va ortiqcha bo'sh joylarni olib tashlaymiz (masalan: "$ 25 000" -> "25000")
#     toza_narx = msg.text.replace("$", "").replace(" ", "").strip()
#
#     if toza_narx.isdigit():
#         await state.update_data(narx=toza_narx)
#         data = await state.get_data()
#
#         n = (
#             "Tugadi! Sizning mashinangiz:\n\n"
#             f"Rangi: {data['rang']}\n"
#             f"Modeli: {data['model']}\n"
#             f"Narxi: {data['narx']}$"
#         )
#
#         await msg.answer(n)
#         await state.clear()
#     else:
#         await msg.answer("Narxni faqat raqam (yoki $ belgisi) bilan kiriting!")
import re
from aiogram import Router, types, filters
from aiogram.fsm.context import FSMContext
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aaaaa.anketa_state import AnketaState

rt = Router()

bot_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="@otabek2352bot",
                url="https://t.me/otabek2352bot",
            )
        ]
    ]
)


@rt.message(filters.Command("anketa"))
async def anketa(msg: types.Message, state: FSMContext):
    await msg.answer("Bizga qanday rangdagi mashina bermoqchisiz?", reply_markup=bot_kb)
    await state.set_state(AnketaState.rang)


@rt.message(AnketaState.rang)
async def rang(msg: types.Message, state: FSMContext):
    if not msg.text:
        await msg.answer("Iltimos, mashina rangini matn ko'rinishida kiriting!")
        return

    rang_matni = msg.text.strip()
    # Faqat harflar (lotin/kirill) va probelga ruxsat beramiz
    if not re.fullmatch(r"[A-Za-zА-Яа-яЁёЎўҚқҒғҲҳ\s-]+", rang_matni):
        await msg.answer("Iltimos, rang nomini faqat harflar bilan kiriting!")
        return

    await state.update_data(rang=rang_matni)
    await msg.answer("Mashina modelini kiriting:")
    await state.set_state(AnketaState.model)


@rt.message(AnketaState.model)
async def model(msg: types.Message, state: FSMContext):
    if not msg.text:
        await msg.answer("Iltimos, mashina modelini matn ko'rinishida kiriting!")
        return

    model_matni = msg.text.strip()
    await state.update_data(model=model_matni)
    data = await state.get_data()
    rang_nomi = data["rang"]

    await msg.answer(f"Sizning {rang_nomi} {model_matni} narxini kiriting:")
    await state.set_state(AnketaState.narx)


@rt.message(AnketaState.narx)
async def narx(msg: types.Message, state: FSMContext):
    if not msg.text:
        await msg.answer("Iltimos, narxni matn ko'rinishida kiriting!")
        return

    # "$" va ortiqcha bo'sh joylarni olib tashlaymiz (masalan: "$ 25 000" -> "25000")
    toza_narx = msg.text.replace("$", "").replace(" ", "").strip()

    if toza_narx.isdigit():
        await state.update_data(narx=toza_narx)
        data = await state.get_data()

        n = (
            "Tugadi! Sizning mashinangiz:\n\n"
            f"Rangi: {data['rang']}\n"
            f"Modeli: {data['model']}\n"
            f"Narxi: {data['narx']}$"
        )

        await msg.answer(n)
        await state.clear()
    else:
        await msg.answer("Narxni faqat raqam (yoki $ belgisi) bilan kiriting!")