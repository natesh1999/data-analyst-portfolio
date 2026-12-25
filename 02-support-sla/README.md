# Support Ticket & SLA Analytics

**Goal:** Measure ticket resolution against SLA targets.

**Data:** `tickets.csv`, 1,500 tickets created in 2025. SLA targets: Critical 4h, High 8h, Medium 24h, Low 72h. The data is synthetic, and its patterns were built into the generator, so the findings are for practice only.

**Run** (from the main folder, after installing requirements): `python 02-support-sla/analysis.py` (Windows: `py 02-support-sla/analysis.py`)

## Findings
- 88.8% of tickets are resolved; 168 are still pending.
- 66.8% of resolved tickets met SLA.
- Average satisfaction is 3.97 when SLA is met and 2.57 when it is missed.
- Network has the lowest SLA compliance (63.5%).

## Charts
![sla_by_team](charts/sla_by_team.png)
![tickets_by_priority](charts/tickets_by_priority.png)

## Power BI dashboard (to be built)
Load the CSV with **Get data > Text/CSV**, then add:
- `Tickets = COUNTROWS(tickets)`
- `Backlog = CALCULATE([Tickets], tickets[status] <> "Resolved")`
- `SLA Met % = DIVIDE(COUNTROWS(FILTER(tickets, tickets[status] = "Resolved" && tickets[resolution_hours] <= tickets[sla_hours])), CALCULATE([Tickets], tickets[status] = "Resolved"))`
- `Avg CSAT = AVERAGE(tickets[csat])`
- KPI cards, SLA by team, tickets by priority, team slicer.
