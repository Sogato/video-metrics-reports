"""
Точка входа CLI-приложения для формирования отчётов по метрикам YouTube видео.

Разбирает аргументы командной строки, читает указанные CSV-файлы, находит нужный отчёт
в реестре по имени из --report и выводит результат в консоль таблицей.

Ошибки пользователя (несуществующий файл, неизвестный отчёт) обрабатываются и приводят
к завершению программы с ненулевым кодом выхода без стектрейса.

Пример запуска:
    python main.py --files data/stats1.csv data/stats2.csv --report clickbait
"""

# Стандартные библиотеки
import argparse
import sys

# Сторонние библиотеки
from tabulate import tabulate

# Локальные импорты
from csv_reader import read_files
from reports.registry import get_report, available_reports

# Формат отображения таблицы для tabulate
TABLE_FORMAT = 'pipe'


def main() -> int:
    """
    Обрабатывает аргументы, формирует отчёт и выводит его в консоль.

    Returns:
        int: Код возврата для sys.exit.
            0 — успех, 1 — ошибка пользователя (файл или отчёт не найдены).
    """

    args = _parse_args()

    try:
        rows = read_files(args.files)
        report_class = get_report(args.report)
    except (FileNotFoundError, ValueError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1

    report = report_class()
    report_rows = report.build(rows)

    print(tabulate(report_rows, headers='keys', tablefmt=TABLE_FORMAT))
    return 0


def _parse_args() -> argparse.Namespace:
    """
    Описывает и разбирает аргументы командной строки.

    Returns:
        argparse.Namespace: Объект с атрибутами files (list[str]) и report (str).
    """

    parser = argparse.ArgumentParser(
        description='Формирование отчётов по метрикам YouTube видео из CSV-файлов.'
    )
    parser.add_argument(
        '--files',
        nargs='+',
        required=True,
        help='Пути к одному или нескольким CSV-файлам с метриками видео.'
    )
    parser.add_argument(
        '--report',
        required=True,
        help=f"Имя отчёта. Доступные: {', '.join(available_reports())}."
    )
    return parser.parse_args()


if __name__ == '__main__':
    sys.exit(main())
