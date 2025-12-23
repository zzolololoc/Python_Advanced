import unittest
import datetime

from module_03_ci_culture_beginning.homework.hw4.person import Person


class PersonTest(unittest.TestCase):
    """
    Класс для тестирования класса Person.

    Методы:
        setUp(): Подготовка объекта для тестирования.
        test_get_age(): Тестирует метод get_age().
        test_set_name(): Тестирует метод set_name().
        test_set_address(): Тестирует метод set_address().
        test_get_address(): Тестирует метод get_address().
        test_is_homeless(): Тестирует метод is_homeless().
    """
    def setUp(self):
        """
        Метод для подготовки данных для тестов. Создает объект Person с заданными
        параметрами.

        Возвращает:
            None
        """
        self.person = Person('Bogdan', 2006, 'Gagarina 44a')


    def test_get_age(self):
        """
        Тестирует метод get_age() класса Person. Проверяет, что возраст человека рассчитывается
        корректно, используя текущий год.

        Возвращает:
            None
        """
        current_year = datetime.datetime.now().year
        expected_age = current_year - 2006
        self.assertEqual(self.person.get_age(), expected_age)


    def test_set_age(self):
        """
        Тестирует метод set_name() класса Person. Проверяет, что имя человека корректно изменяется.

        Возвращает:
            None
        """
        self.assertEqual(self.person.get_name(), 'Bogdan')


    def test_set_name(self):
        """
        Тестирует метод set_name() класса Person. Проверяет, что имя человека можно установить
        на новое.

        Возвращает:
            None
        """
        self.person.set_name('Maxim')
        self.assertEqual(self.person.get_name(), 'Maxim')


    def test_set_address(self):
        """
        Тестирует метод set_address() класса Person. Проверяет, что адрес человека можно изменить.

        Возвращает:
            None
        """
        self.person.set_address('Lenina 153')
        self.assertEqual(self.person.get_address(), 'Lenina 153')


    def test_get_address(self):
        """
        Тестирует метод get_address() класса Person. Проверяет, что адрес человека можно получить.

        Возвращает:
            None
        """
        self.assertEqual(self.person.get_address(), 'Gagarina 44a')


    def test_is_homeless(self):
        """
        Тестирует метод is_homeless() класса Person. Проверяет, что человек считается бездомным,
        если у него нет адреса.

        Возвращает:
            None
        """
        self.person.set_address('')
        self.assertTrue(self.person.is_homeless())
        self.person.set_address('Gagarina 44a')
        self.assertFalse(self.person.is_homeless())


if __name__ == '__main__':
    unittest.main()