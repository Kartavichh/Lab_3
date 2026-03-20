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


if __name__ == "__main__":
    revenue_by_day, total_revenue, best_product, best_qty = analyze_sales("sales.csv")

    print("Выручка по дням:")
    for day in sorted(revenue_by_day):
        print(f"{day}: {revenue_by_day[day]:.2f}")

    print(f"\nОбщая выручка за период: {total_revenue:.2f}")
    print(f"\nСамый продаваемый товар: {best_product} (кол-во: {best_qty})")