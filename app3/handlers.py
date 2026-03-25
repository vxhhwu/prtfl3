import re
from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart, Command
from aiogram.enums import ChatAction
import asyncio

import db

db.init_db()

router = Router()

ALLOWED_PATTERN = re.compile(r'^[\d\s\+\-\*/\(\)\.]+$')

def safe_eval(expression: str):
    """Безопасно вычисляет выражение, содержащее только числа и базовые операторы."""
    expr = expression.replace(" ", "")
    if not ALLOWED_PATTERN.match(expr):
        raise ValueError("Недопустимые символы в выражении")
    try:
        result = eval(expr, {"__builtins__": None}, {})
        return str(result)
    except ZeroDivisionError:
        raise ValueError("Деление на ноль")
    except Exception:
        raise ValueError("Ошибка в выражении")

@router.message(CommandStart())
async def start(message: Message):
    await message.bot.send_chat_action(chat_id=message.from_user.id, action=ChatAction.TYPING)
    await asyncio.sleep(0.5)
    await message.answer(
        "Привет! Я бот-калькулятор.\n"
        "Используй команду /calc <выражение> (например, /calc 2+2*3).\n"
        "/history — показать последние 10 вычислений.\n"
        "/clearhistory — очистить историю."
    )

@router.message(Command("calc"))
async def calc_command(message: Message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2:
        await message.answer("Формат: /calc <выражение> (например, /calc 2+2*3)")
        return

    expression = args[1].strip()
    try:
        result = safe_eval(expression)
        db.add_calculation(message.from_user.id, expression, result)
        await message.answer(f"🧮 {expression} = {result}")
    except ValueError as e:
        await message.answer(f"❌ Ошибка: {e}")

@router.message(Command("history"))
async def history_command(message: Message):
    rows = db.get_history(message.from_user.id, limit=10)
    if not rows:
        await message.answer("История пуста.")
        return

    text = "📜 Последние вычисления:\n"
    for expr, res, created_at in rows:
        date_str = created_at[:16]
        text += f"• {expr} = {res} ({date_str})\n"
    await message.answer(text)

@router.message(Command("clearhistory"))
async def clear_history_command(message: Message):
    db.clear_history(message.from_user.id)
    await message.answer("История очищена.")