import sys


def decrypt(encryption: str) -> str:
    """
        Функция для расшифровки строки. Строка с точками используется для удаления
        символов из результата. Каждые две точки подряд удаляют последний добавленный символ.

        Параметры:
            encryption (str): Строка, содержащая символы для расшифровки. Точки ('.')
                               используются для удаления предыдущих символов.

        Возвращает:
            str: Расшифрованная строка.
        """
    result: list = []
    dots: int = 0
    for symbol in encryption:
        if symbol != '.':
            result.append(symbol)
            dots = 0
            continue

        dots += 1
        if dots == 2 and result:
            result.pop()
            dots = 0

    return ''.join(result)


if __name__ == '__main__':
    data: str = sys.stdin.read()
    decryption: str = decrypt(data)
    print(decryption)
