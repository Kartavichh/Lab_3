import pytest
from Lab_3 import analyze_sales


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

    revenue_by_day, total_revenue, best_product, best_qty = analyze_sales(file_path)

    assert revenue_by_day["2024-01-01"] == 140.0


def test_total_revenue_for_period(tmp_path):
    csv_data = """дата,товар,количество,цена_за_единицу
2024-01-01,Хлеб,2,30
2024-01-02,Молоко,1,80
2024-01-02,Сыр,3,100
"""
    file_path = create_csv_file(tmp_path, csv_data)

    revenue_by_day, total_revenue, best_product, best_qty = analyze_sales(file_path)

    assert total_revenue == 440.0


def test_best_selling_product(tmp_path):
    csv_data = """дата,товар,количество,цена_за_единицу
2024-01-01,Хлеб,2,30
2024-01-02,Молоко,5,80
2024-01-03,Сыр,3,100
"""
    file_path = create_csv_file(tmp_path, csv_data)

    revenue_by_day, total_revenue, best_product, best_qty = analyze_sales(file_path)

    assert best_product == "Молоко"
    assert best_qty == 5


def test_same_product_on_different_days(tmp_path):
    csv_data = """дата,товар,количество,цена_за_единицу
2024-01-01,Хлеб,2,30
2024-01-02,Хлеб,3,30
"""
    file_path = create_csv_file(tmp_path, csv_data)

    revenue_by_day, total_revenue, best_product, best_qty = analyze_sales(file_path)

    assert revenue_by_day["2024-01-01"] == 60.0
    assert revenue_by_day["2024-01-02"] == 90.0
    assert best_product == "Хлеб"
    assert best_qty == 5


def test_decimal_price_calculation(tmp_path):
    csv_data = """дата,товар,количество,цена_за_единицу
2024-01-01,Йогурт,2,49.5
"""
    file_path = create_csv_file(tmp_path, csv_data)

    revenue_by_day, total_revenue, best_product, best_qty = analyze_sales(file_path)

    assert revenue_by_day["2024-01-01"] == 99.0
    assert total_revenue == 99.0