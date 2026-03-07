from typing import Generator

A = 29
C = 27
T_0 = 16
B = 256

def generate_new(count_: int) -> Generator[int, None, None]:
    prev = None
    for _ in range(count_):
        # Для самого первого
        if prev is None:
            prev = T_0
            res = T_0
        else:
            next_elem = (A * prev + C) % B
            prev = next_elem
            res = next_elem
        yield res
