"""
Тесты модуля csv_reader.

Проверяется чтение одного и нескольких файлов, приведение числовых колонок к float,
а также обработка несуществующего файла.

Для создания временных CSV используется встроенная pytest tmp_path.
Она даёт уникальную временную директорию на каждый тест и сама её чистит.
"""

# Стандартные библиотеки
from pathlib import Path

# Сторонние библиотеки
import pytest

# Локальные импорты
from csv_reader import read_files


# Заголовок CSV в том виде, в котором файлы приходят по ТЗ.
CSV_HEADER = 'title,ctr,retention_rate,views,likes,avg_watch_time'


def _write_csv(directory: Path, name: str, rows: list[str]) -> Path:
    """
    Создаёт CSV-файл с заголовком и переданными строками, возвращает путь.

    Хелпер, чтобы каждый тест не повторял одну и ту же возню с записью файла.
    """

    path = directory / name
    content = '\n'.join([CSV_HEADER, *rows]) + '\n'
    path.write_text(content, encoding='utf-8')
    return path


def test_reads_single_file(tmp_path):
    # Один файл. На выходе один словарь с ожидаемыми значениями
    path = _write_csv(
        tmp_path,
        'stats.csv',
        ['Video A,20.0,30.0,1000,100,5.0'],
    )

    rows = read_files([str(path)])

    assert rows == [{
        'title': 'Video A',
        'ctr': 20.0,
        'retention_rate': 30.0,
        'views': 1000.0,
        'likes': 100.0,
        'avg_watch_time': 5.0,
    }]


def test_reads_multiple_files_and_concatenates(tmp_path):
    # Несколько файлов. Строки объединяются в один список в порядке передачи файлов
    first = _write_csv(tmp_path, 'stats1.csv', ['Video A,20.0,30.0,1000,100,5.0'])
    second = _write_csv(tmp_path, 'stats2.csv', ['Video B,10.0,80.0,2000,200,7.0'])

    rows = read_files([str(first), str(second)])

    titles = [row['title'] for row in rows]
    assert titles == ['Video A', 'Video B']


def test_numeric_columns_are_converted_to_float(tmp_path):
    # Все числовые колонки приводятся к float, title остаётся строкой
    path = _write_csv(
        tmp_path,
        'stats.csv',
        ['Video,20,30,1000,100,5'],
    )

    row = read_files([str(path)])[0]

    assert row['title'] == 'Video'
    assert isinstance(row['ctr'], float)
    assert isinstance(row['retention_rate'], float)
    assert isinstance(row['views'], float)
    assert isinstance(row['likes'], float)
    assert isinstance(row['avg_watch_time'], float)


def test_missing_file_raises_file_not_found(tmp_path):
    # При несуществующем пути ожидаем FileNotFoundError
    missing = tmp_path / 'does_not_exist.csv'

    with pytest.raises(FileNotFoundError):
        read_files([str(missing)])


def test_empty_file_list_returns_empty(tmp_path):
    # Список файлов пуст, возвращается пустой список без ошибок
    assert read_files([]) == []


def test_file_with_only_header_returns_empty(tmp_path):
    # Файл валидный, но передаём отчёту пустой список
    path = _write_csv(tmp_path, 'empty.csv', [])

    assert read_files([str(path)]) == []
