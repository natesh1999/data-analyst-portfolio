"""Recreates the three synthetic datasets. The CSV files are already included,
so you only need this if you want to change the data."""
import csv
import random
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def save(path, header, rows):
    with open(ROOT / path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def sales():
    random.seed(7)
    products = [("Laptop", "Electronics", 55000), ("Phone", "Electronics", 22000),
                ("Chair", "Furniture", 7000), ("Desk", "Furniture", 12000),
                ("Headphones", "Accessories", 2500)]
    days = [date(2025, 1, 1) + timedelta(n) for n in range(365)]
    weights = [1.8 if d.month in (10, 11) else 1.0 for d in days]  # festive season
    rows = []
    for i, d in enumerate(sorted(random.choices(days, weights, k=2000)), 1):
        product, category, price = random.choice(products)
        region = random.choices(["South", "North", "West", "East"], [35, 27, 23, 15])[0]
        rows.append([f"ORD{i:05d}", d, region, product, category, random.randint(1, 4),
                     price, round(price * random.uniform(0.6, 0.85))])
    save("01-sales-performance/sales.csv",
         ["order_id", "order_date", "region", "product", "category", "quantity",
          "unit_price", "unit_cost"], rows)


def tickets():
    random.seed(21)
    sla = {"Critical": 4, "High": 8, "Medium": 24, "Low": 72}
    rows = []
    for i in range(1, 1501):
        created = datetime(2025, 1, 1) + timedelta(hours=random.randint(0, 8759))
        team = random.choice(["L1 Support", "L2 Support", "Applications", "Network"])
        priority = random.choices(list(sla), [8, 20, 45, 27])[0]
        status = random.choices(["Resolved", "Open", "In Progress"], [88, 5, 7])[0]
        resolved, hours, csat = "", "", ""
        if status == "Resolved":
            hours = round(sla[priority] * random.uniform(0.2, 1.35), 1)
            resolved = (created + timedelta(hours=hours)).isoformat(sep=" ", timespec="minutes")
            met = hours <= sla[priority]
            csat = random.choices([1, 2, 3, 4, 5], [3, 7, 15, 40, 35] if met else [20, 30, 25, 18, 7])[0]
        rows.append([f"TKT{i:05d}", created.isoformat(sep=" ", timespec="minutes"), resolved,
                     team, priority, status, sla[priority], hours, csat])
    save("02-support-sla/tickets.csv",
         ["ticket_id", "created_at", "resolved_at", "team", "priority", "status",
          "sla_hours", "resolution_hours", "csat"], rows)


def employees():
    random.seed(42)
    rows = []
    for i in range(1, 1001):
        tenure = random.randint(0, 15)
        income = random.randrange(25000, 140001, 1000)
        satisfaction = random.randint(1, 4)
        chance = 0.08 + (0.18 if tenure < 2 else 0) + (0.14 if satisfaction == 1 else 0) \
            + (0.08 if income < 45000 else 0)
        rows.append([f"E{i:04d}", random.choice(["IT", "Sales", "Finance", "HR", "Operations"]),
                     tenure, income, satisfaction, "Yes" if random.random() < chance else "No"])
    save("03-employee-attrition/employees.csv",
         ["employee_id", "department", "tenure_years", "monthly_income",
          "job_satisfaction", "attrition"], rows)


if __name__ == "__main__":
    sales()
    tickets()
    employees()
    print("Datasets created.")
