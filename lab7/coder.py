from utils import CoderInterface
from . import gamma_generator
from .des import DesCoder
from .des_utils import *

__all__ = [
    'Lab7Coder',
]


def get_initial_gamma(elem_count: int, elem_len: int) -> list[int]:
    result = []
    for num in gamma_generator.generate_new(elem_count):
        result.extend(get_int_bit_list(num, elem_len))
    return result


class Lab7Coder(CoderInterface):
    k = 64

    def __init__(self, container_text: str = ''):
        super().__init__(container_text)
        self.des_coder = DesCoder(container_text)

    def encode(self, msg: str) -> str:
        result = []
        input_block = get_initial_gamma(8, self.k)

        for sym in msg:
            # Левые k бит открытого текст
            sym_bits = get_symbol_bit_list(sym)
            input_block_text = get_bit_list_text(input_block)

            # Шифрование входного блока
            encoded_input_block = self.des_coder.des_encode(input_block_text)
            encoded_input_block = get_text_bits_list(encoded_input_block)

            # k-битовый вектор помещается в k правых бит входного блока
            input_block = input_block[self.k::] + encoded_input_block[0:self.k]

            # Гаммирование
            output_block = lists_xor(sym_bits, encoded_input_block[0:self.k])

            result.append(get_bit_list_text(output_block))

        return ''.join(result)

    def decode(self, msg: str) -> str:
        return self.encode(msg)
