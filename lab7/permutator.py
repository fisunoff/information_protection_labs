class Permutator:
    def __init__(self, key: list[int]):
        self.key = key
        self.reverse_key = self.__get_reverse_key()

    def __get_reverse_key(self) -> list[int]:
        """Получение обратного ключа перестановки"""
        back_key = [0 for _ in range(len(self.key))]
        for ind, val in enumerate(self.key):
            back_key[val - 1] = ind + 1
        return back_key

    def direct(self, list_: list[int]):
        return [list_[ind - 1] for ind in self.key]

    def reverse(self, list_: list[int]):
        return [list_[ind - 1] for ind in self.reverse_key]

initial_block_permutator = Permutator(
    key=[
        58, 50, 42, 34, 26, 18, 10, 2, 60, 52, 44, 36, 28, 20, 12, 4,
        62, 54, 46, 38, 30, 22, 14, 6, 64, 56, 48, 40, 32, 24, 16, 8,
        57, 49, 41, 33, 25, 17, 9, 1, 59, 51, 43, 35, 27, 19, 11, 3,
        61, 53, 45, 37, 29, 21, 13, 5, 63, 55, 47, 39, 31, 23, 15, 7
    ]
)

reverse_block_permutator = Permutator(
    key=[
        40, 8, 48, 16, 56, 24, 64, 32, 39, 7, 47, 15, 55, 23, 63, 31,
        38, 6, 46, 14, 54, 22, 62, 30, 37, 5, 45, 13, 53, 21, 61, 29,
        36, 4, 44, 12, 52, 20, 60, 28, 35, 3, 43, 11, 51, 19, 59, 27,
        34, 2, 42, 10, 50, 18, 58, 26, 33, 1, 41, 9, 49, 17, 57, 25,
    ]
)

block_permutator = Permutator(
    key=[
        16, 7, 20, 21, 29, 12, 28, 17, 1, 15, 23, 26, 5, 18, 31, 10,
        2, 8, 24, 14, 32, 27, 3, 9, 19, 13, 30, 6, 22, 11, 4, 25
    ]
)