import abc
from typing import Generator


class CoderInterface(abc.ABC):
    def __init__(self, container_text: str = ''):
        self.container_text = container_text

    @abc.abstractmethod
    def encode(self, msg: str) -> str:
        ...

    @abc.abstractmethod
    def decode(self, msg: str) -> str:
        ...


def split_to_blocks(list_: list[int], block_len: int = 8) -> Generator[list[int], None, None]:
    """Разбиение списка на блоки заданной длины"""
    for i in range(0, len(list_), block_len):
        yield list_[i:i + block_len]


def get_text_bits_list(text: str) -> list[int]:
    """Перевод строки в список битов (UTF-8)"""
    result = []
    # Кодируем в байты, чтобы кириллица обрабатывалась корректно (по 2 байта на символ)
    for byte in text.encode('utf-8'):
        bin_str = format(byte, '08b')
        result.extend([int(bit) for bit in bin_str])
    return result
