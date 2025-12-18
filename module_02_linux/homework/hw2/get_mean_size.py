"""
Удобно направлять результат выполнения команды напрямую в программу с помощью конвейера (pipe):

$ ls -l | python3 get_mean_size.py

Напишите функцию get_mean_size, которая на вход принимает результат выполнения команды ls -l,
а возвращает средний размер файла в каталоге.
"""

import sys


def get_mean_size(lines) -> float:
    """
    Вычисляет средний размер из списка строк, содержащих данные о файлах или объектах.

    Функция обрабатывает строки, начиная со второй (пропуская заголовок),
    и собирает пятый элемент каждой строки (если строка начинается с '-' и элемент существует),
    предполагая, что это числовое значение размера. Затем вычисляет среднее значение
    всех найденных размеров.

    :param lines: Список строк с данными. Каждая строка должна содержать информацию о размере
                  в пятой колонке (индекс 4). Заголовок первой строки игнорируется.
    :type lines: List[str]
    :return: Среднее значение размеров. Если подходящих данных нет, возвращает 0.
    :rtype: float

    Пример использования:
    >>> lines = [
    ...     "Header line",
    ...     "- rw-r--r-- 1 user group 1234 Jan 01 file1",
    ...     "- rw-r--r-- 1 user group 5678 Jan 01 file2"
    ... ]
    >>> get_mean_size(lines)
    3456.0
    """

    sizes = []

    for line in lines[1:]:
        if line.startswith('-'):
            parts = line.split()
            if len(parts) >= 5:
                try:
                    sizes.append(int(parts[4]))
                except ValueError:
                    pass

    if sizes:
        mean_size = sum(sizes) / len(sizes)
    else:
        mean_size = 0

    return mean_size


if __name__ == '__main__':
    data: str = sys.stdin.read()
    mean_size: float = get_mean_size(data)
    print(mean_size)
