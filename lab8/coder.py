import re
from typing import Generator

from utils import get_text_bits_list

def split_to_blocks(list_: list[int], block_len: int = 8) -> Generator[list[int], None, None]:
    """Разбиение списка на блоки заданной длины"""
    for i in range(0, len(list_), block_len):
        yield list_[i:i + block_len]


class Coder:
    def __init__(self, container_text: str = ''):
        self.container_text = container_text
        # В качестве маркера окончания используем нулевой символ (Null byte)
        self.end_marker = '\0'

    @staticmethod
    def _normalize_container(text: str) -> str:
        """
        Заменяет 2 и более пробелов на 1 пробел после знаков окончания предложения.
        """
        # Ищем знаки препинания (. ! ?), за которыми идет 2 или более пробелов
        return re.sub(r'([.!?]+)\s{2,}', r'\1 ', text)

    def encode(self, msg: str) -> str:
        text = self._normalize_container(self.container_text)

        # Добавляем маркер окончания к сообщению и переводим в биты
        msg_with_marker = msg + self.end_marker
        bits = get_text_bits_list(msg_with_marker)

        # Ищем все возможные позиции для встраивания (знак препинания + ровно 1 пробел)
        matches = list(re.finditer(r'[.!?]+ ', text))
        capacity = len(matches)

        if len(bits) > capacity:
            raise ValueError(f'Контейнер имеет недостаточную длину для данного сообщения! ({len(bits)} из {capacity})')

        # Встраивание сообщения
        res = ''
        last_idx = 0
        for i, bit in enumerate(bits):
            match = matches[i]
            # Добавляем кусок текста до пробела включительно
            res += text[last_idx:match.end()]

            # Если бит равен 1, добавляем второй пробел (первый уже добавлен строкой выше)
            if bit == 1:
                res += ' '

            last_idx = match.end()

        res += text[last_idx:]

        return res

    def decode(self, msg: str) -> str:
        # Ищем все знаки препинания, за которыми идет 1 или 2 пробела
        matches = re.finditer(r'[.!?]+( {1,2})', msg)

        bits = []
        for match in matches:
            spaces = match.group(1)
            # 2 пробела = бит 1, 1 пробел = бит 0
            if len(spaces) == 2:
                bits.append(1)
            else:
                bits.append(0)

        # Собираем байты из полученных битов
        byte_array = bytearray()
        for block in split_to_blocks(bits, 8):
            if len(block) < 8:
                break

            byte_val = int(''.join(map(str, block)), 2)

            if byte_val == 0:
                break

            byte_array.append(byte_val)

        return byte_array.decode('utf-8', errors='ignore')
