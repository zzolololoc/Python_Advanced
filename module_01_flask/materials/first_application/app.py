import datetime
from flask import Flask

app = Flask(__name__)
counter = 0

@app.route('/test')
def test_function():
    now = datetime.datetime.now().utcnow()
    return f'Это новая тестовая страничка, ответ сгенерирован в {now}'

@app.route("/hello/world")
def router_hello_func():
    return 'Hello, World!'

@app.route("/counter")
def router_counter_func():
    global counter
    counter += 1
    return f'Число заходов на эту страницу: {counter}'