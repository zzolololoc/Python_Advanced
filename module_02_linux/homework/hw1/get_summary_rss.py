"""
С помощью команды ps можно посмотреть список запущенных процессов.
С флагами aux эта команда выведет информацию обо всех процессах, запущенных в системе.

Запустите эту команду и сохраните выданный результат в файл:

$ ps aux > output_file.txt

Столбец RSS показывает информацию о потребляемой памяти в байтах.

Напишите функцию get_summary_rss, которая на вход принимает путь до файла с результатом выполнения команды ps aux,
а возвращает суммарный объём потребляемой памяти в человекочитаемом формате.
Это означает, что ответ надо перевести в байты, килобайты, мегабайты и так далее.
"""
import os.path


def get_summary_rss(ps_output_file_path: str) -> str:
    """
    Рассчитывает суммарное потребление памяти (RSS) процессов из файла вывода команды `ps`.

    Функция читает файл, где каждая строка содержит информацию о процессе (например, вывод `ps aux`),
    суммирует значения RSS (Resident Set Size) всех процессов и возвращает результат в удобочитаемом формате
    с автоматическим определением единиц измерения (B, KiB, MiB, GiB, TiB).

    :param ps_output_file_path: Путь к текстовому файлу с выводом команды `ps aux`.
    :type ps_output_file_path: str
    :return: Суммарное потребление памяти всеми процессами в человекочитаемом формате.
             Если файл не найден, возвращается сообщение об ошибке.
    :rtype: str

    Пример использования:
    >>> get_summary_rss('output_file.txt')
    '123.45 MiB'
    """

    if not os.path.exists(ps_output_file_path):
        return "К сожалению, такой путь не найден..."

    total_rss = 0

    with open(ps_output_file_path, 'r') as file:
        lines = file.readlines()

    lines = lines[1:]

    for line in lines:
        columns = line.split()
        rss_value = int(columns[5])
        total_rss += rss_value


    units = ["B", "KiB", "MiB", "GiB", "TiB"]
    unit_idx = 0

    while total_rss > 1024 and unit_idx < len(units) - 1:
        total_rss /= 1024
        unit_idx += 1

    result = f"{round(total_rss, 2)} {units[unit_idx]}"
    return result

if __name__ == '__main__':
    path: str = 'output_file.txt'
    summary_rss: str = get_summary_rss(path)
    print(summary_rss)

