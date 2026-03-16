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
    def __init__(self, container_text: str = ''):
        super().__init__(container_text)
        self.des_coder = DesCoder(container_text)

    def encode(self, msg: str) -> str:
        result = []

        input_block = get_initial_gamma(8, 8)

        block_size = 8
        for chunk_id in range(0, len(msg), block_size):
            text_chunk = msg[chunk_id: chunk_id + block_size]

            chunk_bits = get_text_bits_list(text_chunk)

            input_block_text = get_bit_list_text(input_block)
            encoded_gamma_text = self.des_coder.des_encode(input_block_text)
            encoded_gamma_bits = get_text_bits_list(encoded_gamma_text)

            input_block = encoded_gamma_bits

            gamma_bits_to_use = encoded_gamma_bits[:len(chunk_bits)]

            output_bits = lists_xor(chunk_bits, gamma_bits_to_use)

            result.append(get_bit_list_text(output_bits))

        return ''.join(result)

    def decode(self, msg: str) -> str:
        return self.encode(msg)
