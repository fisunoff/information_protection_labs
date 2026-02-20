def get_text_bits_list(text: str) -> list[int]:
    """Перевод строки в список битов (UTF-8)"""
    result = []
    # Кодируем в байты, чтобы кириллица обрабатывалась корректно (по 2 байта на символ)
    for byte in text.encode('utf-8'):
        bin_str = format(byte, '08b')
        result.extend([int(bit) for bit in bin_str])
    return result
