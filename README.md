# 📦 Mystery Delivery System — FastBox Logistics Simulator

A clean, modular Python simulation of a package delivery system for the fictional company **FastBox**.

---

## 🗂️ Project Structure

```
mystery_delivery_system/
├── data/
│   └── input.json        ← Input: warehouses, agents, packages
├── src/
│   ├── __init__.py       ← Makes src a Python package
│   ├── loader.py         ← Reads and validates JSON input
│   ├── distance.py       ← Euclidean distance + nearest agent logic
│   ├── assigner.py       ← Assigns packages to nearest agents
│   ├── simulator.py      ← Simulates full delivery journeys
│   └── reporter.py       ← Generates and saves the final report
├── output/
│   └── report.json       ← Auto-generated after simulation
├── main.py               ← Entry point: run this file
└── README.md
```

---

## ▶️ How to Run

```bash
# No external dependencies needed — uses only Python stdlib
python main.py
```

---

## 🧠 Core Logic

### 1. Package Assignment
Each package is assigned to the **nearest agent** using Euclidean distance from the agent's current position to the package's warehouse:

```
distance = √( (x2 - x1)² + (y2 - y1)² )
```

### 2. Delivery Simulation
Each delivery has **2 legs**:
- **Leg 1**: Agent → Warehouse (pick up)
- **Leg 2**: Warehouse → Destination (deliver)

After each delivery, the agent's position updates to the destination.

### 3. Report KPIs
| Metric | Description |
|---|---|
| `packages_delivered` | All delivered package IDs |
| `total_distance` | Sum of all agents' travel |
| `efficiency` | Avg distance per package (lower = better) |
| `best_agent` | Agent with most deliveries |

---

## 📊 Sample Output

```
Packages Delivered : 5 ['P1', 'P4', 'P2', 'P5', 'P3']
Total Distance     : 214.56 units
Efficiency Score   : 42.91 units/package
Best Agent         : A1 🏆
```

---

## 🌟 Bonus Features (Ideas to Stand Out)

- **Priority packages**: Mark some packages as urgent and assign first
- **Agent capacity**: Limit how many packages each agent can carry
- **Visual map**: Use `matplotlib` to plot the delivery routes
- **Route optimization**: Sort packages by proximity to minimize backtracking
- **REST API**: Wrap in FastAPI to accept live package requests
