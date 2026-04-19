"""
Реестр доступных отчётов.

Модуль хранит явное соответствие имени отчёта и его класса в словаре REPORTS и
предоставляет функции для получения класса по имени и списка доступных отчётов.

Чтобы добавить новый отчёт, нужно:
    1. Создать новый модуль в пакете reports с классом-наследником Report.
    2. Импортировать класс в этом файле.
    3. Добавить запись в словарь REPORTS, где ключ — имя отчёта, а значение — сам класс.
"""

# Стандартные библиотеки
from typing import Type

# Локальные импорты
from reports.base import Report
from reports.clickbait import ClickbaitReport


# Соответствие имени отчёта и его класса.
REPORTS: dict[str, Type[Report]] = {
    'clickbait': ClickbaitReport,
}


def get_report(name: str) -> Type[Report]:
    """
    Возвращает класс отчёта по его имени.

    Args:
        name (str): Имя отчёта из параметра --report.

    Returns:
        Type[Report]: Класс отчёта, соответствующий имени.

    Raises:
        ValueError: Если отчёт с таким именем не зарегистрирован.
            Сообщение об ошибке содержит список доступных отчётов.
    """

    if name not in REPORTS:
        available = ', '.join(sorted(REPORTS)) or '(нет зарегистрированных отчётов)'
        raise ValueError(
            f"Отчёт '{name}' не найден. Доступные отчёты: {available}"
        )
    return REPORTS[name]


def available_reports() -> list[str]:
    """
    Возвращает список имён всех зарегистрированных отчётов.

    Используется для формирования сообщений об ошибках и для подсказки пользователю.

    Returns:
        list[str]: Имена зарегистрированных отчётов в алфавитном порядке.
    """

    return sorted(REPORTS)
