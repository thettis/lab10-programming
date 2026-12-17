# Лабораторная работа № 10. Файлы и комплексные задачи (DevOps-скрипт)

Код к лабораторной работе по основам программирования: файловый ввод-вывод,
CSV и анализ логов.

## Задания

| Файл | Задание |
|------|---------|
| `task1.py`, `app.log` | Задание 1: строки с ERROR |
| `task2.py`, `numbers.txt` | Задание 2: сумма, среднее, максимум |
| `devops.py`, `app.log` | Комплексная задача: анализ логов, отчёт `report.txt` |
| `task3_variant3.py`, `task3_variant3.cpp`, `purchases.csv` | Мини-группы, вариант 3: список покупок |

## Самостоятельная работа

| Файл | Задание |
|------|---------|
| `samost/notes.py` | СР 1: запись в `notes.txt` (режим `a`) и чтение |
| `samost/numbers_stats.py` | СР 2: случайные числа в `numbers.txt`, сумма и среднее в `result.txt` |
| `samost/grades_csv.py`, `samost/grades_csv.cpp`, `samost/grades.csv` | СР 3: средний балл студента из CSV (Python + C++) |
| `samost/error_filter.py` | СР 4: строки с ERROR в `errors.txt` |
| `samost/log_stats.py` | СР 5: счётчики ERROR/WARNING/INFO в `report.txt` |
| `samost/todo.py` | СР 6: To-Do список в `tasks.txt` (`[ ]` / `[X]`) |
| `samost/safe_read.py`, `samost/safe_read.cpp` | СР 7: безопасное чтение файла (Python + C++) |

## Запуск (из папки lab10/samost)

```bash
python notes.py
python numbers_stats.py
python grades_csv.py
python error_filter.py
python log_stats.py
python todo.py
python safe_read.py
```

C++ (из папки lab10/samost):

```bash
g++ -std=c++17 -o grades_csv grades_csv.cpp && grades_csv
g++ -std=c++17 -o safe_read safe_read.cpp && safe_read
```
