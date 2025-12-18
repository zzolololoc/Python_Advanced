"""
Реализуйте приложение для учёта финансов, умеющее запоминать, сколько денег было потрачено за день,
а также показывать затраты за отдельный месяц и за целый год.

В программе должно быть три endpoints:

/add/<date>/<int:number> — сохранение информации о совершённой в рублях трате за какой-то день;
/calculate/<int:year> — получение суммарных трат за указанный год;
/calculate/<int:year>/<int:month> — получение суммарных трат за указанные год и месяц.

Дата для /add/ передаётся в формате YYYYMMDD, где YYYY — год, MM — месяц (от 1 до 12), DD — число (от 01 до 31).
Гарантируется, что переданная дата имеет такой формат и она корректна (никаких 31 февраля).
"""

from flask import Flask

app = Flask(__name__)

storage = storage = {
    2025: {               # год
        'total': 1000,     # суммарные расходы за год
        1: {               # месяц
            'total': 500,  # суммарные расходы за месяц
            1: 200,        # расходы за 1 число
            2: 300
        },
        2: {...}
    }
}


@app.route("/add/<date>/<int:number>")
def add(date: str, number: int):
    """
    Добавляет указанную сумму расходов в хранилище по дате.

    Параметры:
    ----------
    date : str
        Дата в формате YYYYMMDD (например, "20251218").
    number : int
        Сумма расходов для добавления (в рублях).

    Логика:
    -------
    1. Парсит дату на год, месяц и день.
    2. Создает необходимые ключи в словаре `storage`, если их нет.
    3. Увеличивает:
       - суммарные расходы за год,
       - суммарные расходы за месяц,
       - расходы за конкретный день.

    Возвращает:
    -----------
    str
        Подтверждение добавления расходов, например:
        "Добавлено 500 рублей в 20251218".

    Ошибки:
    -------
    - Возвращает HTTP 400, если дата имеет неверный формат.
    """

    try:
        year = int(date[:4])
        month = int(date[4:6])
        day = int(date[6:8])
    except ValueError:
        return "Неверный форматы даты", 400


    storage.setdefault(year, {}).setdefault('total', 0)
    storage[year].setdefault(month, {}).setdefault('total', 0)
    storage[year][month].setdefault(day, 0)

    storage[year]['total'] += number
    storage[year][month]['total'] += number
    storage[year][month][day] += number

    return f"Добавлено {number} рублей в {date}"


@app.route("/calculate/<int:year>")
def calculate_year(year: int):
    """
        Вычисляет суммарные расходы за указанный год.

        Параметры:
        ----------
        year : int
            Год для расчета расходов.

        Возвращает:
        -----------
        str
            Сумма расходов за год в виде строки.
            Если данные за год отсутствуют, возвращает "0".
        """
    if year not in storage:
        return "0"
    return str(storage[year]['total'])


@app.route("/calculate/<int:year>/<int:month>")
def calculate_month(year: int, month: int):
    """
        Вычисляет суммарные расходы за указанный месяц конкретного года.

        Параметры:
        ----------
        year : int
            Год для расчета расходов.
        month : int
            Месяц для расчета расходов.

        Возвращает:
        -----------
        str
            Сумма расходов за месяц в виде строки.
            Если данные за год или месяц отсутствуют, возвращает "0".
        """
    if year not in storage or month not in storage[year]:
        return "0"
    return str(storage[year][month]['total'])


if __name__ == "__main__":
    app.run(debug=True)
