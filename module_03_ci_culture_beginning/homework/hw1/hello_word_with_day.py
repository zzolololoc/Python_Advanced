from datetime import datetime

from flask import Flask

app = Flask(__name__)

GREETINGS = (
    'Хорошего понедельника',
    'Хорошего вторника',
    'Хорошей среды',
    'Хорошего четверга',
    'Хорошей пятницы',
    'Хорошей субботы',
    'Хорошего воскресенья'
)


@app.route('/hello-world/<name>')
def hello_world(name: str) -> str:
    """
        Эндпоинт Flask-приложения, который приветствует пользователя и сообщает приветствие
        в зависимости от дня недели.

        Параметры:
            name (str): Имя пользователя, которое передается в URL.

        Возвращает:
            str: Сообщение с приветствием, включающее имя пользователя и соответствующее
                 приветствие для текущего дня недели.
        """
    weekday: int = datetime.today().weekday()
    greeting: str = GREETINGS[weekday]
    return f'Привет, {name}. {greeting}!'


if __name__ == '__main__':
    app.run(debug=True)
