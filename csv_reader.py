"""
Чтение CSV-файлов с метриками YouTube видео.

Модуль читает один или несколько CSV-файлов и возвращает их содержимое
единым списком словарей, готовым к передаче в отчёт.
Числовые поля при чтении приводятся к соответствующим типам (к float),
чтобы отчёты работали с данными, а не со строками.

Содержимое файлов считается валидным согласно ТЗ, поэтому парсинг
значений не оборачивается в try/except. Единственная ожидаемая ошибка
на уровне чтения — отсутствие файла, она пробрасывается наверх как
FileNotFoundError и обрабатывается в точке входа.
"""

# Стандартные библиотеки
import csv
from pathlib import Path


# Колонки, значения которых нужно привести к числу при чтении.
NUMERIC_COLUMNS = {'ctr', 'retention_rate', 'views', 'likes', 'avg_watch_time'}


def read_files(paths: list[str]) -> list[dict]:
    """
    Читает несколько CSV-файлов и объединяет их строки в один список.

    Args:
        paths (list[str]): Пути к CSV-файлам с метриками видео.

    Returns:
        list[dict]: Все строки из всех файлов в едином списке.
            Числовые поля уже приведены к нужным типам.
    """

    rows: list[dict] = []
    for path in paths:
        rows.extend(_read_single_file(path))
    return rows


def _read_single_file(path: str) -> list[dict]:
    """
    Читает один CSV-файл и возвращает его строки как список словарей.

    Args:
        path (str): Путь к CSV-файлу.

    Returns:
        list[dict]: Строки файла со значениями, приведёнными к нужным типам.

    Raises:
        FileNotFoundError: Если файла не существует по указанному пути.
    """

    file_path = Path(path)
    if not file_path.is_file():
        raise FileNotFoundError(f"Файл не найден: {path}")

    with file_path.open(encoding='utf-8', newline='') as csv_file:
        reader = csv.DictReader(csv_file)
        return [_convert_row(row) for row in reader]


def _convert_row(row: dict) -> dict:
    """
    Приводит значения числовых колонок строки к float.

    Текстовые колонки (например, title) остаются строками без изменений.
    Имена числовых колонок заданы константой NUMERIC_COLUMNS.

    Args:
        row (dict): Строка CSV, все значения которой пока являются строками.

    Returns:
        dict: Та же строка, где числовые значения приведены к float.
    """

    return {
        column: float(value) if column in NUMERIC_COLUMNS else value
        for column, value in row.items()
    }
