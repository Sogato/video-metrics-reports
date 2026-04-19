"""
Тесты точки входа.

Проверяется, что main корректно проходит весь путь (аргументы -> чтение -> отчёт -> вывод)
и возвращает правильные коды выхода при ошибках пользователя.
"""

# Стандартные библиотеки
from pathlib import Path

# Локальные импорты
import main as main_module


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


def test_successful_run_prints_report(tmp_path, monkeypatch, capsys):
    # Положительный сценарий: один кликбейт и одно нормальное видео, в выводе остаётся только кликбейт
    path = _write_csv(
        tmp_path,
        'stats.csv',
        [
            'Clickbait video,20.0,30.0,1000,100,5.0',
            'Good video,5.0,80.0,2000,200,7.0',
        ],
    )
    monkeypatch.setattr(
        'sys.argv',
        ['main.py', '--files', str(path), '--report', 'clickbait'],
    )

    exit_code = main_module.main()
    captured = capsys.readouterr()

    assert exit_code == 0
    assert 'Clickbait video' in captured.out
    assert 'Good video' not in captured.out


def test_missing_file_returns_error_code(tmp_path, monkeypatch, capsys):
    # Несуществующий файл: программа не падает, возвращает код 1
    missing = tmp_path / 'nope.csv'
    monkeypatch.setattr(
        'sys.argv',
        ['main.py', '--files', str(missing), '--report', 'clickbait'],
    )

    exit_code = main_module.main()
    captured = capsys.readouterr()

    assert exit_code == 1
    assert 'Ошибка' in captured.err


def test_unknown_report_returns_error_code(tmp_path, monkeypatch, capsys):
    # Неизвестный отчёт: ведём себя так же, как при несуществующем файле, код 1
    path = _write_csv(tmp_path, 'stats.csv', ['Video,20.0,30.0,1000,100,5.0'])
    monkeypatch.setattr(
        'sys.argv',
        ['main.py', '--files', str(path), '--report', 'nonexistent'],
    )

    exit_code = main_module.main()
    captured = capsys.readouterr()

    assert exit_code == 1
    assert 'Ошибка' in captured.err
