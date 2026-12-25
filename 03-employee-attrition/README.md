# Employee Attrition Analysis

**Goal:** See which groups leave more often.

**Data:** `employees.csv`, 1,000 employees. The data is synthetic, and its patterns were built into the generator, so the findings are for practice only.

**Run** (from the main folder, after installing requirements): `python 03-employee-attrition/analysis.py` (Windows: `py 03-employee-attrition/analysis.py`)

## Findings
- Overall attrition is 15.4% (154 leavers).
- Employees with 0-1 years leave most (30.0%).
- Income below INR 45,000 a month: 20.5% attrition.
- Lowest job satisfaction (score 1): 26.3% attrition.
- Department differences are small (13.3% to 17.4%) and should not be read as meaningful.

## Charts
![attrition_by_tenure](charts/attrition_by_tenure.png)
![attrition_by_income](charts/attrition_by_income.png)

## Power BI dashboard (to be built)
Load the CSV with **Get data > Text/CSV**, then add:
- `Employees = COUNTROWS(employees)`
- `Leavers = CALCULATE([Employees], employees[attrition] = "Yes")`
- `Attrition % = DIVIDE([Leavers], [Employees])`
- Cards, attrition by department, tenure and satisfaction, department slicer.
