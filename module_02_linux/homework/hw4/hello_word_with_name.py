"""
Реализуйте endpoint /hello-world/<имя>, который возвращает строку «Привет, <имя>. Хорошей пятницы!».
Вместо хорошей пятницы endpoint должен уметь желать хорошего дня недели в целом, на русском языке.

Пример запроса, сделанного в субботу:

/hello-world/Саша  →  Привет, Саша. Хорошей субботы!
"""

from flask import Flask
from datetime import datetime
app = Flask(__name__)

@app.route('/hello-world/<name>')
def hello_world(name):
    """
    Генерирует приветственное сообщение для пользователя.

    Параметры:
    ----------
    name : str
        Имя пользователя, переданное в URL.

    Возвращает:
    -----------
    str
        Приветственное сообщение с пожеланием хорошего дня недели.
        Формат сообщения зависит от дня недели.
    """

    global weekday
    global days_week
    if weekday == 0 or weekday == 1 or weekday == 3 or weekday == 7:
        return (f"Привет, <b>{name}</b>!"
                f"\n<br>Хорошего <b>{days_week.get(weekday)}</b></br>")
    elif weekday == 2 or weekday == 4 or weekday == 5:
        return (f"Привет, {name}!"
                f"\nХорошей {days_week.get(weekday)}")

weekday = datetime.today().weekday()
days_week = {0:"понедельника", 1:"вторника", 2:"среды",3:"четверга", 4:"пятницы", 5:"субботы", 6:"воскресенья"}


if __name__ == '__main__':
    app.run(debug=True)

