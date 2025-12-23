from datetime import datetime


class Person:
    """
    Класс, представляющий человека с именем, годом рождения и адресом.

    Атрибуты:
        name (str): Имя человека.
        yob (int): Год рождения человека.
        address (str): Адрес человека (по умолчанию пустая строка).

    Методы:
        get_age() -> int: Возвращает возраст человека, основываясь на текущем году.
        get_name() -> str: Возвращает имя человека.
        set_name(name: str) -> None: Устанавливает имя человека.
        set_address(address: str) -> None: Устанавливает адрес человека.
        get_address() -> str: Возвращает адрес человека.
        is_homeless() -> bool: Проверяет, является ли человек бездомным (адрес отсутствует или пуст).
    """
    def __init__(self, name: str, year_of_birth: int, address: str = '') -> None:
        """
        Инициализирует объект Person с заданным именем, годом рождения и необязательным адресом.

        Параметры:
            name (str): Имя человека.
            year_of_birth (int): Год рождения человека.
            address (str, опционально): Адрес человека (по умолчанию пустая строка).
        """
        self.name: str = name
        self.yob: int = year_of_birth
        self.address: str = address

    def get_age(self) -> int:
        """
        Возвращает возраст человека, основываясь на текущем году.

        Возвращает:
            int: Возраст человека.
        """
        now = datetime.now()
        return now.year - self.yob

    def get_name(self) -> str:
        """
        Возвращает имя человека.

        Возвращает:
            str: Имя человека.
        """
        return self.name

    def set_name(self, name: str) -> None:
        """
        Устанавливает имя человека.

        Параметры:
            name (str): Новое имя человека.
        """
        self.name = name

    def set_address(self, address: str) -> None:
        """
        Устанавливает адрес человека.

        Параметры:
            address (str): Новый адрес человека.
        """
        self.address = address

    def get_address(self) -> str:
        """
        Возвращает адрес человека.

        Возвращает:
            str: Адрес человека.
        """
        return self.address

    def is_homeless(self) -> bool:
        """
        Проверяет, является ли человек бездомным (адрес отсутствует или пуст).

        Возвращает:
            bool: True, если человек бездомный, иначе False.
        """
        return self.address is None or self.address == ''
