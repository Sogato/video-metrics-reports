"""
Тесты отчёта ClickbaitReport.

Проверяется логика фильтрации (включая граничные значения), сортировка по убыванию CTR
и корректный набор колонок в итоговой таблице.
"""

# Локальные импорты
from reports.clickbait import ClickbaitReport


def _row(title: str, ctr: float, retention_rate: float) -> dict:
    """
    Собирает строку в формате, который возвращает csv_reader.

    Дополнительные колонки (views, likes, avg_watch_time) добавлены,
    чтобы вход был максимально похож на реальные данные и проверял,
    что отчёт корректно игнорирует лишние поля.
    """

    return {
        'title': title,
        'ctr': ctr,
        'retention_rate': retention_rate,
        'views': 1000.0,
        'likes': 100.0,
        'avg_watch_time': 5.0,
    }


class TestFilter:
    """Фильтрация строк по условиям ctr > 15 и retention_rate < 40."""

    def test_keeps_row_with_high_ctr_and_low_retention(self):
        # Кликбейт: оба условия выполнены, строка должна остаться
        rows = [_row('clickbait', ctr=20.0, retention_rate=30.0)]
        assert ClickbaitReport().filter_rows(rows) == rows

    def test_drops_row_with_low_ctr(self):
        # CTR ниже порога, значит видео не кликбейт
        rows = [_row('low_ctr', ctr=10.0, retention_rate=30.0)]
        assert ClickbaitReport().filter_rows(rows) == []

    def test_drops_row_with_high_retention(self):
        # Удержание выше порога, видео не кликбейт
        rows = [_row('good_content', ctr=20.0, retention_rate=60.0)]
        assert ClickbaitReport().filter_rows(rows) == []

    def test_ctr_boundary_is_strict(self):
        # Граница по CTR: ctr == 15 не должен пройти, условие строгое (>)
        rows = [_row('boundary_ctr', ctr=15.0, retention_rate=30.0)]
        assert ClickbaitReport().filter_rows(rows) == []

    def test_retention_boundary_is_strict(self):
        # Граница по удержанию: retention_rate == 40 не должен пройти, условие строгое (<)
        rows = [_row('boundary_retention', ctr=20.0, retention_rate=40.0)]
        assert ClickbaitReport().filter_rows(rows) == []

    def test_empty_input_gives_empty_output(self):
        # Пустой вход: пустой выход, не падаем
        assert ClickbaitReport().filter_rows([]) == []


class TestSort:
    """Сортировка по убыванию CTR."""

    def test_sorts_by_ctr_descending(self):
        # Самые кликбейтные (высокий CTR) должны оказаться наверху
        rows = [
            _row('low', ctr=16.0, retention_rate=30.0),
            _row('high', ctr=25.0, retention_rate=30.0),
            _row('mid', ctr=20.0, retention_rate=30.0),
        ]
        titles = [row['title'] for row in ClickbaitReport().sort_rows(rows)]
        assert titles == ['high', 'mid', 'low']


class TestBuild:
    """Шаблонный метод build: фильтр + сортировка + отбор колонок."""

    def test_returns_only_report_columns(self):
        # В итоговых словарях должны остаться только title, ctr, retention_rate
        rows = [_row('video', ctr=20.0, retention_rate=30.0)]
        result = ClickbaitReport().build(rows)
        assert list(result[0].keys()) == ['title', 'ctr', 'retention_rate']
