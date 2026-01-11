"""
Для каждого поля и валидатора в эндпоинте /registration напишите юнит-тест,
который проверит корректность работы валидатора. Таким образом, нужно проверить, что существуют наборы данных,
которые проходят валидацию, и такие, которые валидацию не проходят.
"""

import unittest
from hw1_registration import app


class RegistrationTestCase(unittest.TestCase):
    def setUp(self):
        """Настройка тестового клиента перед каждым тестом"""
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        self.client = app.test_client()


    def base_request(self, data):
        """Базовый метод для отправки POST-запроса"""
        return self.client.post('/registration', data=data, follow_redirects=True)


    def test_valid_all_fields(self):
        """Тест: все поля заполнены корректно"""
        data = {
            'email': 'test@example.com',
            'phone': 9998887766,
            'name': 'John Doe',
            'address': 'Moscow, Red Square',
            'index': 123456,
            'comment': 'Test comment'
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Successfully registered user', response.data)


    def test_email_valid(self):
        """Тест email: корректный email"""
        data = {
            'email': 'user@domain.com',
            'phone': 9998887766,
            'name': 'Test',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 200)


    def test_email_missing(self):
        """Тест email: поле отсутствует"""
        data = {
            'phone': 9998887766,
            'name': 'Test',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)
        self.assertIn(b'email', response.data.lower())


    def test_email_empty(self):
        """Тест email: пустая строка"""
        data = {
            'email': '',
            'phone': 9998887766,
            'name': 'Test',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)


    def test_email_invalid_format(self):
        """Тест email: некорректный формат"""
        data = {
            'email': 'not-an-email',
            'phone': 9998887766,
            'name': 'Test',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)
        self.assertIn(b'email', response.data.lower())


    def test_email_invalid_format2(self):
        """Тест email: некорректный формат без @"""
        data = {
            'email': 'userdomain.com',
            'phone': 9998887766,
            'name': 'Test',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)


    def test_phone_valid(self):
        """Тест phone: корректный 10-значный номер"""
        data = {
            'email': 'test@example.com',
            'phone': 1234567890,
            'name': 'Test',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 200)

    def test_phone_missing(self):
        """Тест phone: поле отсутствует"""
        data = {
            'email': 'test@example.com',
            'name': 'Test',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)
        self.assertIn(b'phone', response.data.lower())


    def test_phone_too_short(self):
        """Тест phone: номер короче 10 цифр"""
        data = {
            'email': 'test@example.com',
            'phone': 12345,
            'name': 'Test',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)
        self.assertIn(b'phone', response.data.lower())


    def test_phone_too_long(self):
        """Тест phone: номер длиннее 10 цифр"""
        data = {
            'email': 'test@example.com',
            'phone': 12345678901,
            'name': 'Test',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)


    def test_phone_not_a_number(self):
        """Тест phone: не число"""
        data = {
            'email': 'test@example.com',
            'phone': 'not-a-number',
            'name': 'Test',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)


    def test_phone_edge_min(self):
        """Тест phone: граничное значение - минимальное (1000000000)"""
        data = {
            'email': 'test@example.com',
            'phone': 1000000000,
            'name': 'Test',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 200)


    def test_phone_edge_max(self):
        """Тест phone: граничное значение - максимальное (9999999999)"""
        data = {
            'email': 'test@example.com',
            'phone': 9999999999,
            'name': 'Test',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 200)


    def test_phone_below_min(self):
        """Тест phone: ниже минимального (999999999)"""
        data = {
            'email': 'test@example.com',
            'phone': 999999999,
            'name': 'Test',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)


    def test_name_valid(self):
        """Тест name: корректное имя"""
        data = {
            'email': 'test@example.com',
            'phone': 9998887766,
            'name': 'John Smith',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 200)


    def test_name_missing(self):
        """Тест name: поле отсутствует"""
        data = {
            'email': 'test@example.com',
            'phone': 9998887766,
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)
        self.assertIn(b'name', response.data.lower())


    def test_name_empty(self):
        """Тест name: пустая строка"""
        data = {
            'email': 'test@example.com',
            'phone': 9998887766,
            'name': '',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)


    def test_address_valid(self):
        """Тест address: корректный адрес"""
        data = {
            'email': 'test@example.com',
            'phone': 9998887766,
            'name': 'Test',
            'address': 'Moscow, Red Square, 1',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 200)


    def test_address_missing(self):
        """Тест address: поле отсутствует"""
        data = {
            'email': 'test@example.com',
            'phone': 9998887766,
            'name': 'Test',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)
        self.assertIn(b'address', response.data.lower())


    def test_address_empty(self):
        """Тест address: пустая строка"""
        data = {
            'email': 'test@example.com',
            'phone': 9998887766,
            'name': 'Test',
            'address': '',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)


    def test_index_valid(self):
        """Тест index: корректный индекс"""
        data = {
            'email': 'test@example.com',
            'phone': 9998887766,
            'name': 'Test',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 200)


    def test_index_missing(self):
        """Тест index: поле отсутствует"""
        data = {
            'email': 'test@example.com',
            'phone': 9998887766,
            'name': 'Test',
            'address': 'Address'
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)
        self.assertIn(b'index', response.data.lower())


    def test_index_empty_string(self):
        """Тест index: пустая строка (не число)"""
        data = {
            'email': 'test@example.com',
            'phone': 9998887766,
            'name': 'Test',
            'address': 'Address',
            'index': ''
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)


    def test_index_not_a_number(self):
        """Тест index: не число"""
        data = {
            'email': 'test@example.com',
            'phone': 9998887766,
            'name': 'Test',
            'address': 'Address',
            'index': 'not-a-number'
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)


    def test_index_negative(self):
        """Тест index: отрицательное число"""
        data = {
            'email': 'test@example.com',
            'phone': 9998887766,
            'name': 'Test',
            'address': 'Address',
            'index': -123
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 200)


    def test_comment_valid(self):
        """Тест comment: с комментарием"""
        data = {
            'email': 'test@example.com',
            'phone': 9998887766,
            'name': 'Test',
            'address': 'Address',
            'index': 123456,
            'comment': 'Some comment here'
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 200)

    def test_comment_empty(self):
        """Тест comment: пустой комментарий"""
        data = {
            'email': 'test@example.com',
            'phone': 9998887766,
            'name': 'Test',
            'address': 'Address',
            'index': 123456,
            'comment': ''
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 200)

    def test_comment_missing(self):
        """Тест comment: поле отсутствует (должно работать)"""
        data = {
            'email': 'test@example.com',
            'phone': 9998887766,
            'name': 'Test',
            'address': 'Address',
            'index': 123456
        }
        response = self.base_request(data)
        self.assertEqual(response.status_code, 200)


    def test_all_fields_missing(self):
        """Тест: все обязательные поля отсутствуют"""
        data = {}
        response = self.base_request(data)
        self.assertEqual(response.status_code, 400)


if __name__ == '__main__':
    unittest.main()
