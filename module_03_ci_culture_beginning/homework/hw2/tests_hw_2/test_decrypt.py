import unittest
from module_03_ci_culture_beginning.homework.hw2.decrypt import decrypt


class TestDecrypt(unittest.TestCase):
    """
    Класс для тестирования функции decrypt.
    Проверяет различные случаи дешифрования строк с точками и минусами.
    """
    def test_no_dots(self):
        """
        Проверка строки без точек.
        Ожидается, что строка останется неизменной.
        """
        self.assertEqual(decrypt('абра-кадабра'), 'абра-кадабра')

    def test_two_dots(self):
        """
        Проверка строки с двумя точками подряд.
        Ожидается удаление одного символа перед точками.
        """
        self.assertEqual(decrypt('абраа..-кадабра'), 'абра-кадабра')

    def test_three_dots_with_minus(self):
        """
        Проверка строки с тремя точками и минусом.
        Ожидается удаление символа перед точками и минусом.
        """
        self.assertEqual(decrypt('абраа..-.кадабра'), 'абра-кадабра')

    def test_double_dashes(self):
        """
        Проверка строки с двойным минусом.
        Ожидается удаление символа перед точками и минусами.
        """
        self.assertEqual(decrypt('абра--..кадабра'), 'абра-кадабра')

    def test_triple_dots_and_minus(self):
        """
        Проверка строки с тремя точками и минусом.
        Ожидается правильное удаление символов.
        """
        self.assertEqual(decrypt('абрау...-кадабра'), 'абра-кадабра')

    def test_only_dots(self):
        """
        Проверка строки, состоящей только из точек.
        Ожидается пустая строка.
        """
        self.assertEqual(decrypt('абра........'), '')

    def test_trailing_a_and_dots(self):
        """
        Проверка строки с точками и буквой в конце.
        Ожидается, что останется только последняя буква.
        """
        self.assertEqual(decrypt('абр......a.'), 'a')

    def test_numbers_and_dots(self):
        """
        Проверка строки с числами и точками.
        Ожидается удаление точек.
        """
        self.assertEqual(decrypt('1..2.3'), '23')

    def test_single_dot(self):
        """
        Проверка строки с одной точкой.
        Ожидается пустая строка.
        """
        self.assertEqual(decrypt('.'), '')

    def test_long_dots(self):
        """
        Проверка строки с длинной последовательностью точек.
        Ожидается пустая строка, так как точек слишком много.
        """
        self.assertEqual(decrypt('1.......................'), '')


if __name__ == '__main__':
    unittest.main()
