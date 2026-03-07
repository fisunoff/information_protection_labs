from typing import Generator

from utils import split_to_blocks


def split_text_to_blocks(msg: str) -> Generator[str, None, None]:
    """Разбиение текста на блоки по 64 бита"""
    # Чтобы было покороче, взял ASCII коды
    # Заметим, что 1 символ == 1 байт, значит, надо разбить на блоки по 8 символов

    block_len = 8

    result = []
    for ind, sym in enumerate(msg):
        # Начало блока
        if ind % block_len == 0:
            result = []

        result.append(sym)

        # Это был последний символ блока, можем вернуть блок
        if ind % block_len == block_len - 1:
            yield ''.join(result)

def get_text_bits_list(text: str) -> list[int]:
    """Текст в список битов"""
    result = []
    for sym in text:
        result.extend(get_symbol_bit_list(sym))
    return result

def get_symbol_bit_list(symbol: str) -> list[int]:
    """Преобразование символа в массив битов"""
    code = ord(symbol)
    return get_int_bit_list(code, len_=8)

def get_int_bit_list(num: int, len_=8) -> list[int]:
    """Преобразование числа в список бит"""
    num_str = bin(num)[2::]
    num_str = num_str.zfill(len_)
    return list(map(int, num_str))

def get_bit_list_text(list_: list[int]) -> str:
    """Перевод списка бит в строку"""
    parts = split_to_blocks(list_, 8)
    result = []
    for part in parts:
        bin_str = ''.join(map(str, part))
        symbol_code = int(bin_str, 2)
        result.append(chr(symbol_code))
    return ''.join(result)

def lists_xor(list_1: list[int], list_2: list[int]) -> list[int]:
    """Сложение по модулю 2 элементов списка"""
    result = []
    for el_1, el_2 in zip(list_1, list_2):
        result.append(int(bool(el_1) != bool(el_2)))
    return result
