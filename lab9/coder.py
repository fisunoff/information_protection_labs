import re
from typing import Generator

from utils import get_text_bits_list, split_to_blocks

NBSP_CHAR = chr(160)

class Coder:
    def __init__(self, container_text: str = ''):
        self.container_text = container_text
        # В качестве маркера окончания используем нулевой символ (Null byte)
        self.end_marker = '\0'

    @staticmethod
    def _normalize_container(text: str) -> list[str]:
        """
        Получаем список строк
        """
        return [st.strip() for st in text.split('\n')]

    def encode(self, msg: str) -> str:

        #text - исх сообщение
        #msg - что зашифровать
        text = self._normalize_container(self.container_text)

        # Добавляем маркер окончания к сообщению и переводим в биты
        msg_with_marker = msg + self.end_marker
        bits = get_text_bits_list(msg_with_marker)

        capacity = len(text) * 2

        if len(bits) > capacity:
            raise ValueError(f'Контейнер имеет недостаточную длину для данного сообщения! ({len(bits)} из {capacity})')

        # Встраивание сообщения
        for i in range(0, len(bits) // 2):
            if bits[i * 2] == 0:
                text[i] += ' '
            else:
                text[i] += NBSP_CHAR

            if bits[i * 2 + 1] == 0:
                text[i] += ' '
            else:
                text[i] += NBSP_CHAR

        return '\n'.join(text)

    def decode(self, msg: str) -> str:
        text = list(msg.split('\n'))
        bits = []
        byte_array = bytearray()

        for row in text:
            if len(row) >= 2:
                if row[-2] == ' ':
                    bits.append(0)
                elif row[-2] == NBSP_CHAR:
                    bits.append(1)
                if row[-1] == ' ':
                    bits.append(0)
                elif row[-1] == NBSP_CHAR:
                    bits.append(1)

        # Собираем байты из полученных битов
        byte_array = bytearray()
        for block in split_to_blocks(bits, 8):
            if len(block) < 8:
                break

            byte_val = int(''.join(map(str, block)), 2)

            if byte_val == 0:
                break

            byte_array.append(byte_val)

        return byte_array.decode('utf-8')
