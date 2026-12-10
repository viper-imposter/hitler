from aiogram import filters, types, Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State

rt = Router()

class CarState(StatesGroup):
    car_name = State()
    car_color = State()
    car_brand = State()
    car_price = State()
    car_year = State()

@rt.message(F.chat.type.in_(("private")), filters.Command("car"))
async def reklama_hand(msg: types.Message, state: FSMContext):
    await msg.answer("mashina nomi nima?")
    await state.set_state(CarState.car_name)


@rt.message(CarState.car_name)
async def car_name(msg: types.Message, state: FSMContext):
    mashina = msg.text
    if msg.text.isalpha():
        await msg.answer(f"{mashina} ga rang tanlang")
        await state.set_state(CarState.car_color)
        await state.update_data(name=msg.text)
    else:
        await msg.answer("mashina nomi xato, qayta kirit")
        await state.set_state(CarState.car_name)


@rt.message(CarState.car_color)
async def car_color(msg: types.Message, state: FSMContext):
    await msg.answer("mashina markasi nima?")
    await state.update_data(color=msg.text)
    await state.set_state(CarState.car_brand)


@rt.message(CarState.car_brand)
async def car_brand(msg: types.Message, state: FSMContext):
    await msg.answer("mashina narxi qancha?")
    await state.update_data(brand=msg.text)
    await state.set_state(CarState.car_price)


@rt.message(CarState.car_price)
async def car_price(msg: types.Message, state: FSMContext):
    await msg.answer("mashina ishlab chiqarilgan yili?")
    await state.update_data(price=msg.text)
    await state.set_state(CarState.car_year)


@rt.message(CarState.car_year)
async def car_year(msg: types.Message, state: FSMContext):
    await state.update_data(year=msg.text)

    data = await state.get_data()
    await state.clear()

    n = "barcha ma'lumotlar\n"
    n += f"nomi: {data['name']}\n"
    n += f"rang: {data['color']}\n"
    n += f"markasi: {data['brand']}\n"
    n += f"narxi: {data['price']}\n"
    n += f"yili: {data['year']}\n"

    await msg.answer(n)
