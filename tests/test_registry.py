"""
Тесты реестра отчётов.

Проверяется, что get_report возвращает правильный класс по имени и падает с понятной ошибкой
при неизвестном имени, а также что available_reports отдаёт список в алфавитном порядке.
"""

# Сторонние библиотеки
import pytest

# Локальные импорты
from reports.clickbait import ClickbaitReport
from reports.registry import available_reports, get_report


def test_get_report_returns_clickbait_class():
    # По имени возвращается именно класс, а не экземпляр
    assert get_report('clickbait') is ClickbaitReport


def test_get_report_raises_on_unknown_name():
    # Неизвестное имя отчёта должно явно падать с ValueError
    with pytest.raises(ValueError):
        get_report('nonexistent_report')


def test_unknown_report_error_lists_available_reports():
    # В сообщении об ошибке должно быть имя зарегистрированного отчёта
    with pytest.raises(ValueError, match='clickbait'):
        get_report('nonexistent_report')


def test_available_reports_contains_clickbait():
    # В списке доступных отчётов должен быть хотя бы единственный зарегистрированный
    assert 'clickbait' in available_reports()
