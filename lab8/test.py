import unittest

from lab8.coder import Coder


class TestLab8Coder(unittest.TestCase):
    def _test_text(self, open_text: str):
        with open('key.txt', encoding='utf-8') as f:
            key = f.read()
        coder = Coder(key)
        encoded = coder.encode(open_text)
        print(encoded, '\n')
        self.assertEqual(open_text, coder.decode(coder.encode(open_text)))

    def test_open_text_equals_decoded(self):
        self._test_text('1231514')

    def test_russian(self):
        self._test_text('Привет, мир!')
