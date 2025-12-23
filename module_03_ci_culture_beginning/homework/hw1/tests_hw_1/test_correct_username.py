from unittest import TestCase
from module_03_ci_culture_beginning.homework.hw1.hello_word_with_day import app
from datetime import datetime
from freezegun import freeze_time


class TestCorrectUsername(TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        self.app = app.test_client()
        self.base_url = 'hello-world/'


    @freeze_time("2025-12-21 10:00:00")
    def test_can_get_correct_username_with_weekdate(self):
        GREETINGS = (
            'Хорошего понедельника',
            'Хорошего вторника',
            'Хорошей среды',
            'Хорошего четверга',
            'Хорошей пятницы',
            'Хорошей субботы',
            'Хорошего воскресенья'
        )

        user_name = 'username'
        week_date = datetime.today().weekday()
        response = self.app.get(self.base_url + user_name)
        response_text = response.data.decode('utf-8')
        self.assertTrue(GREETINGS[week_date] in response_text)


