"""
Отчёт по кликбейтным видео на YouTube.

Кликбейтным считается видео, у которого одновременно высокий CTR
(пользователи часто кликают на превью) и низкое удержание (досматривают плохо).

Пороговые значения условий заданы константами модуля и могут быть скорректированы.
"""

# Локальные импорты
from reports.base import Report


# CTR выше этого порога (в процентах)
CTR_THRESHOLD = 15

# Удержание ниже этого порога (в процентах)
RETENTION_THRESHOLD = 40


class ClickbaitReport(Report):
    """
    Отчёт, отбирающий видео с высоким CTR и низким удержанием.

    Условия отбора: ctr > CTR_THRESHOLD и retention_rate < RETENTION_THRESHOLD.
    Результат сортируется по убыванию CTR, чтобы самые кликбейтные видео оказались сверху.

    Attributes:
        name (str): Имя отчёта для параметра --report.

        columns (list[str]): Колонки итоговой таблицы в порядке вывода.
    """

    name = 'clickbait'
    columns = ['title', 'ctr', 'retention_rate']

    def filter_rows(self, rows: list[dict]) -> list[dict]:
        """
        Оставляет только строки с высоким CTR и низким удержанием.

        Args:
            rows (list[dict]): Все строки из CSV-файлов.

        Returns:
            list[dict]: Строки, где ctr > CTR_THRESHOLD и retention_rate < RETENTION_THRESHOLD.
        """

        return [
            row for row in rows
            if row['ctr'] > CTR_THRESHOLD
            and row['retention_rate'] < RETENTION_THRESHOLD
        ]

    def sort_rows(self, rows: list[dict]) -> list[dict]:
        """
        Сортирует строки по убыванию CTR.

        Args:
            rows (list[dict]): Строки для сортировки.

        Returns:
            list[dict]: Строки, упорядоченные по CTR от большего к меньшему.
        """

        return sorted(rows, key=lambda row: row['ctr'], reverse=True)
