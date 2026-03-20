---

# 🧪 Лабораторная работа №3

## Тестирование программы анализа CSV-данных с помощью pytest

---

### 📌 Цель работы

Освоить основы модульного тестирования в Python, научиться:

* писать юнит-тесты с использованием `pytest`
* проверять корректность работы функций
* использовать временные файлы для тестирования
* покрывать код тестами
* автоматизировать проверку программы

---

### 📁 Тестируемый код

Тестируется программа из лабораторной работы №2, которая:

* читает данные из CSV-файла
* вычисляет выручку по дням
* вычисляет общую выручку
* определяет самый продаваемый товар

---

### 🧮 Задачи

1. Написать не менее 5 юнит-тестов
2. Проверить:

   * выручку по дням
   * общую выручку
   * определение самого продаваемого товара
   * обработку повторяющихся товаров
   * работу с дробными значениями

---

### 🛠 Используемые инструменты

* Python 3
* `pytest`
* `tmp_path` (временные файлы для тестирования)

---

### 💻 Реализация

#### Функция для анализа данных

```python
import csv
from collections import defaultdict


def analyze_sales(filename):
    revenue_by_day = defaultdict(float)
    qty_by_product = defaultdict(int)
    total_revenue = 0.0

    with open(filename, "r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)

        for row in reader:
            day = row["дата"]
            product = row["товар"]

            qty = int(row["количество"])
            price = float(row["цена_за_единицу"])

            revenue = qty * price

            revenue_by_day[day] += revenue
            qty_by_product[product] += qty
            total_revenue += revenue

    best_product, best_qty = max(qty_by_product.items(), key=lambda x: x[1])

    return dict(revenue_by_day), total_revenue, best_product, best_qty
```

---

#### Юнит-тесты

```python
import pytest
from lab2 import analyze_sales


def create_csv_file(tmp_path, content):
    file_path = tmp_path / "sales.csv"
    file_path.write_text(content, encoding="utf-8")
    return file_path


def test_revenue_by_day_one_day(tmp_path):
    csv_data = """дата,товар,количество,цена_за_единицу
2024-01-01,Хлеб,2,30
2024-01-01,Молоко,1,80
"""
    file_path = create_csv_file(tmp_path, csv_data)

    revenue_by_day, _, _, _ = analyze_sales(file_path)

    assert revenue_by_day["2024-01-01"] == 140.0


def test_total_revenue_for_period(tmp_path):
    csv_data = """дата,товар,количество,цена_за_единицу
2024-01-01,Хлеб,2,30
2024-01-02,Молоко,1,80
2024-01-02,Сыр,3,100
"""
    file_path = create_csv_file(tmp_path, csv_data)

    _, total_revenue, _, _ = analyze_sales(file_path)

    assert total_revenue == 440.0


def test_best_selling_product(tmp_path):
    csv_data = """дата,товар,количество,цена_за_единицу
2024-01-01,Хлеб,2,30
2024-01-02,Молоко,5,80
2024-01-03,Сыр,3,100
"""
    file_path = create_csv_file(tmp_path, csv_data)

    _, _, best_product, best_qty = analyze_sales(file_path)

    assert best_product == "Молоко"
    assert best_qty == 5


def test_same_product_on_different_days(tmp_path):
    csv_data = """дата,товар,количество,цена_за_единицу
2024-01-01,Хлеб,2,30
2024-01-02,Хлеб,3,30
"""
    file_path = create_csv_file(tmp_path, csv_data)

    revenue_by_day, _, best_product, best_qty = analyze_sales(file_path)

    assert revenue_by_day["2024-01-01"] == 60.0
    assert revenue_by_day["2024-01-02"] == 90.0
    assert best_product == "Хлеб"
    assert best_qty == 5


def test_decimal_price_calculation(tmp_path):
    csv_data = """дата,товар,количество,цена_за_единицу
2024-01-01,Йогурт,2,49.5
"""
    file_path = create_csv_file(tmp_path, csv_data)

    revenue_by_day, total_revenue, _, _ = analyze_sales(file_path)

    assert revenue_by_day["2024-01-01"] == 99.0
    assert total_revenue == 99.0
```

---

### ▶ Запуск тестов

Установка `pytest`:

```bash
pip install pytest
```

Запуск:

```bash
pytest test_lab3.py -v
```

---

### 📊 Пример результата

```
Semester_2/Lab_3$ pytest test_lab3.py -v
======================================================= test session starts =======================================================
platform linux -- Python 3.12.3, pytest-7.4.4, pluggy-1.4.0 -- /usr/bin/python3
cachedir: .pytest_cache
rootdir: /home/kartavich/Documents/University/Grade_4/Semester_2/Lab_3
plugins: anyio-4.2.0
collected 5 items                                                                                                                 

test_lab3.py::test_revenue_by_day_one_day PASSED                                                                            [ 20%]
test_lab3.py::test_total_revenue_for_period PASSED                                                                          [ 40%]
test_lab3.py::test_best_selling_product PASSED                                                                              [ 60%]
test_lab3.py::test_same_product_on_different_days PASSED                                                                    [ 80%]
test_lab3.py::test_decimal_price_calculation PASSED                                                                         [100%]

======================================================== 5 passed in 0.04s ========================================================
```

---

### 📊 Результаты работы

В ходе выполнения лабораторной работы были получены навыки:

* написания юнит-тестов
* использования библиотеки `pytest`
* проверки корректности вычислений
* работы с временными файлами
* автоматизации тестирования

---

### 📌 Вывод

В ходе выполнения лабораторной работы №3 были разработаны юнит-тесты для программы анализа продаж.

Тестирование позволило убедиться в корректности работы программы и повысить надёжность кода.

---

