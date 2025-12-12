import os
import time
from datetime import datetime, timedelta

import tronpy.exceptions
from aiogram.filters import CommandStart, Command
from aiogram import Router, F
from aiogram.types import CallbackQuery, Message, FSInputFile
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.filters.command import CommandObject
from config import bot, types
import app.database.requests as rq
from app.text import *

import random
import string
import json
import os
import requests

router = Router()


TRON_GRID_API = "https://api.shasta.trongrid.io/wallet/validateaddress"  # Используй "https://api.trongrid.io/wallet/validateaddress" для mainnet

JSON_FILE_PATH = f'{os.getcwd()}/text.json'


# Функция для чтения JSON-файла
def read_json(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        return {"text": ""}
    except json.JSONDecodeError:
        return {"text": ""}


# Функция для записи в JSON-файл
def write_json(file_path, data):
    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

@router.message(CommandStart())
async def cmd_start(message: Message):
    await rq.set_user(message.from_user.id)
    video_file = FSInputFile(path=os.path.join("video", 'start.mp4'))
    await message.answer_video(video=video_file, caption=TEXT_START, parse_mode="HTML")


@router.message(Command("seller"))
async def cmd_seller(message: Message, command: CommandObject):
    args = command.args
    data = read_json(JSON_FILE_PATH)

    if args:
        exists = check_wallet_exists(args)
        if exists:
            random_string = generate_random_string()
            await rq.set_seller(message.from_user.id, args, message.from_user.username, random_string)
            await message.answer(CMD_SELLER_SUCCESS.format(message.from_user.username, message.from_user.id, data['text']), parse_mode="HTML")
            await message.answer(CMD_SELLER_SUCCESS_PLUS, parse_mode="HTML")
        else:
            await message.answer(CMD_SELLER_SUCCESS_BAD, parse_mode="HTML")
    else:
        await message.answer(CMD_SELLER_BAD, parse_mode="HTML")


@router.message(Command("buyer"))
async def cmd_buyer(message: Message, command):
    args = command.args
    data = read_json(JSON_FILE_PATH)

    if args:
        exists = await rq.get_seller(args)

        if not exists:
            random_string = generate_random_string()
            await rq.set_seller(message.from_user.id, args, message.from_user.username, random_string)
            exists = await rq.get_seller(args)

        if exists:
            await message.answer(
                CMD_BUYER_SUCCESS_PLUS.format(message.from_user.username, message.from_user.id, data['text']),
                parse_mode="HTML")
            await message.answer(
                CMD_BUYER_SUCCESS_MORE.format(message.from_user.username, message.from_user.id, exists['key'],
                                              data['text'], exists['username'], exists['telegram_id']),
                parse_mode="HTML")
        else:
            await message.answer(CMD_BUYER_SUCCESS, parse_mode="HTML")
    else:
        await message.answer(CMD_BUYER_SUCCESS, parse_mode="HTML")

@router.message(Command("escrow_address"))
async def cmd_escrow_address(message: Message, command: CommandObject):
    allowed_user_id = 7666958457

    if message.from_user.id != allowed_user_id:
        return

    args = command.args
    if args:
        data = read_json(JSON_FILE_PATH)
        data['text'] = args
        write_json(JSON_FILE_PATH, data)

        await message.answer(f"Текст успешно обновлен на: {args}", parse_mode="HTML")
    else:
        await message.answer("Вы не указали текст для обновления.", parse_mode="HTML")

@router.message(Command("balance"))
async def cmd_balance(message: Message):
    await message.answer(CMD_BALANCE, parse_mode="HTML")

@router.message(Command("pay_seller"))
async def cmd_pay_seller(message: Message):
    data = read_json(JSON_FILE_PATH)

    await message.answer(CMD_PAY_SELLER.format(data['text']), parse_mode="HTML")

@router.message(Command("commands"))
async def cmd_commands(message: Message):
    await message.answer(CMD_COMMANDS, parse_mode="HTML")

@router.message(Command("refund_payment"))
async def cmd_refund_payment(message: Message):
    data = read_json(JSON_FILE_PATH)

    await message.answer(CMD_REFUND_PAYMENT.format(data['text']), parse_mode="HTML")

@router.message(Command("refund_buyer"))
async def cmd_refund_buyer(message: Message):
    await message.answer(CMD_REFUND_BUYER, parse_mode="HTML")

@router.message(Command("reset"))
async def cmd_reset(message: Message):
    await message.answer(CMD_RESET, parse_mode="HTML")

@router.message(Command("setcodeword"))
async def cmd_setcodeword(message: Message):
    await message.answer(CMD_SETCODEWORD, parse_mode="HTML")

@router.message(Command("verify"))
async def cmd_verify(message: Message):
    await message.answer(CMD_VERIFY, parse_mode="HTML")

@router.message(Command("mystats"))
async def cmd_mystats(message: Message):
    await message.answer(CMD_MYSTATS, parse_mode="HTML")

@router.message(Command("dispute"))
async def cmd_dispute(message: Message):
    await message.answer(CMD_DISPUTE, parse_mode="HTML")

@router.message(Command("video"))
async def cmd_video(message: Message):
    video_file = FSInputFile(path=os.path.join("video", 'cmd_video.mp4'))
    await message.answer_video(video=video_file)

@router.message(Command("whatisescrow"))
async def cmd_whatisescrow(message: Message):
    video_file = FSInputFile(path=os.path.join("video", 'cmd_whatisescrow.mp4'))
    await message.answer_video(video=video_file)


def check_wallet_exists(address):
    try:
        payload = {
            "address": address,
            "visible": True  # Используем True, чтобы передавать адрес в читаемом формате
        }

        headers = {
            "accept": "application/json",
            "content-type": "application/json"
        }

        response = requests.post(TRON_GRID_API, json=payload, headers=headers)

        if response.status_code == 200:
            data = response.json()
            return data.get("result", False)  # Если "result" == True, то адрес валиден

        print(f"Ошибка запроса: {response.status_code} - {response.text}")
        return False

    except Exception as e:
        print(f"Ошибка при проверке адреса: {e}")
        return False


def generate_random_string(length=8):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

