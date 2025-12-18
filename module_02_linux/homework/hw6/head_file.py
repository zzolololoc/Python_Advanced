"""
Реализуйте endpoint, который показывает превью файла, принимая на вход два параметра: SIZE (int) и RELATIVE_PATH —
и возвращая первые SIZE символов файла по указанному в RELATIVE_PATH пути.

Endpoint должен вернуть страницу с двумя строками.
В первой строке будет содержаться информация о файле: его абсолютный путь и размер файла в символах,
а во второй строке — первые SIZE символов из файла:

<abs_path> <result_size><br>
<result_text>

где abs_path — написанный жирным абсолютный путь до файла;
result_text — первые SIZE символов файла;
result_size — длина result_text в символах.

Перенос строки осуществляется с помощью HTML-тега <br>.

Пример:

/head_file/8/docs/simple.txt
/home/user/module_2/docs/simple.txt 8
hello wo

/head_file/12/docs/simple.txt
/home/user/module_2/docs/simple.txt 12
hello world!
"""

from flask import Flask
import os
app = Flask(__name__)


@app.route("/head_file/<int:size>/<path:relative_path>")
def head_file(size: int, relative_path: str):
    """
    Возвращает первые N символов указанного файла.

    Параметры:
    ----------
    size : int
        Количество символов для чтения из файла.
    relative_path : str
        Относительный путь к файлу.

    Возвращает:
    -----------
    str
        HTML-ответ с абсолютным путем к файлу, количеством считанных символов и содержимым.
        В случае ошибки возвращает сообщение об ошибке.
    """

    abs_path = os.path.abspath(relative_path)

    if not os.path.exists(abs_path):
        return f"Ошибка: файл по пути <b>{abs_path}</b> не найден."
    if not os.path.isfile(abs_path):
        return f"Ошибка: путь <b>{abs_path}</b> не является файлом."


    try:
        with open(abs_path, mode="r", encoding="utf-8") as file:
            result_text = file.read(size)
    except Exception() as e:
        return f"Ошибка при открытии файла: {e}"

    result_size = len(result_text)

    response = f"<b>{abs_path}</b> {result_size}<br>{result_text}"
    return response




if __name__ == "__main__":
    app.run(debug=True)
