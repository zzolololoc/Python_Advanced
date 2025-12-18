import datetime
import os

from flask import Flask
import random

app = Flask(__name__)
cars = ["Chevrolet", "Renault", "Ford", "Lada"]
cats = ["корниш-рекс", "русская голубая", "шотландская вислоухая", "мейн-кун", "манчкин"]
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOOK_FILE = os.path.join(BASE_DIR, "war_and_peace.txt")
with open(BOOK_FILE, "r", encoding="utf-8") as book:
    book_text = book.read()
    book_words = book_text.split()

counter = 0


@app.route('/hello_world')
def hello_function():
    return 'Hello, World!'


@app.route('/cars')
def cars_function():
    global cars
    cars = (", ".join(cars))
    return cars


@app.route('/cats')
def cats_function():
    global cats
    return random.choice(cats)


@app.route('/get_time/now')
def time_now_function():
    current_time = datetime.datetime.now()
    return f"Точное время: {current_time}"


@app.route('/get_time/future')
def time_future_function():
    current_time_after_hour = datetime.datetime.now() + datetime.timedelta(hours=1)
    return f"Точное время через час будет: {str(current_time_after_hour)}"

@app.route('/get_random_word')
def random_word_function():
    return random.choice(book_words)


@app.route('/counter')
def counter_function():
    global counter
    counter += 1
    return f'Число заходов на эту страницу: {counter}'


@app.route('/hello/<username>')
def hello_user_function(username):
    return f'Hello, {username}!'


if __name__ == '__main__':
    app.run(debug=True)
