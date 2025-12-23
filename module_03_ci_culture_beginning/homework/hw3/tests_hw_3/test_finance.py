import unittest
from module_03_ci_culture_beginning.homework.hw3.accounting import app, storage


class FinanceAppTestCase(unittest.TestCase):
    """
    Класс для тестирования Flask-приложения "Учёт финансов".
    Проверяет корректность работы всех эндпоинтов.
    """

    @classmethod
    def setUpClass(cls):
        """
        Метод, который выполняется перед запуском всех тестов.
        Здесь инициализируем начальные данные в storage.
        """
        cls.client = app.test_client()  # Создаем тестовый клиент
        cls.client.testing = True  # Включаем режим тестирования
        cls.storage_backup = storage.copy()  # Создаем резервную копию данных

        # Заполняем storage начальными данными для всех тестов
        storage.clear()
        storage[2025] = {
            'total': 1000,
            1: {'total': 500, 1: 200, 2: 300},  # Январь 2025
            2: {'total': 0}  # Февраль 2025
        }

    @classmethod
    def tearDownClass(cls):
        """
        Метод, который выполняется после завершения всех тестов.
        Восстанавливаем данные в storage после тестов.
        """
        storage.clear()
        storage.update(cls.storage_backup)

    def test_add_expense(self):
        """
        Проверка добавления расходов через endpoint /add/<date>/<int:number>.
        """
        print("Перед запросом: ", storage)  # Выводим хранилище до запроса

        # Отправляем запрос на добавление расходов
        response = self.client.get("/add/20251218/300")
        print("После запроса: ", storage)  # Выводим хранилище после запроса

        # Проверка, что запрос прошел успешно
        self.assertEqual(response.status_code, 200)
        self.assertIn("Добавлено 300 рублей в 20251218", response.data.decode())

        # Проверяем, что данные обновились в storage после запроса
        self.assertEqual(storage[2025]['total'], 1300)  # Сумма за год
        self.assertEqual(storage[2025][1]['total'], 800)  # Сумма за месяц
        self.assertEqual(storage[2025][1][18], 300)  # Расходы за день 18

    def test_invalid_date_format(self):
        """
        Проверка обработки некорректного формата даты в endpoint /add/<date>/<int:number>.
        """
        response = self.client.get("/add/2025121X/300")
        self.assertEqual(response.status_code, 400)
        self.assertIn("Неверный форматы даты", response.data.decode())

    def test_calculate_year(self):
        """
        Проверка корректного расчета расходов за год через endpoint /calculate/<int:year>.
        """
        # Тестируем до запроса, чтобы убедиться, что расходы за год правильные
        response = self.client.get("/calculate/2025")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode(), "1300")  # Сумма 1300

    def test_calculate_month(self):
        """
        Проверка корректного расчета расходов за месяц через endpoint /calculate/<int:year>/<int:month>.
        """
        # Тестируем до запроса, чтобы убедиться, что расходы за месяц правильные
        response = self.client.get("/calculate/2025/1")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode(), "800")  # Сумма 800

    def test_calculate_empty_year(self):
        """
        Проверка работы с отсутствующими данными: endpoint /calculate/<int:year>.
        """
        response = self.client.get("/calculate/2026")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode(), "0")

    def test_calculate_empty_month(self):
        """
        Проверка работы с отсутствующими данными за месяц через endpoint /calculate/<int:year>/<int:month>.
        """
        response = self.client.get("/calculate/2025/2")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode(), "0")


if __name__ == "__main__":
    unittest.main()