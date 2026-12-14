# Electronic Components Inventory System

A menu-driven inventory system built with Python and SQLite to track electronic lab components, record issues and returns, and list pending items.

## Features

- Add components with their quantity
- View current stock
- Issue components to students, only if enough stock is available
- Return issued components
- List pending returns

## Tech Stack

- Python 3
- SQLite (built-in `sqlite3` module)

## How to Run

```bash
python sql.py
```

No extra packages are needed. The database file `inventory.db` is created automatically.

## Menu

```
1.Add  2.Stock  3.Issue  4.Return  5.Pending  0.Exit
```

## Database Design

| Table | Columns |
|---|---|
| `components` | `id`, `name`, `quantity` |
| `issues` | `id`, `component_id`, `student`, `qty`, `returned` |

`issues.component_id` references `components.id`.

## SQL Concepts Used

- Table creation with primary keys and `NOT NULL` / `CHECK` constraints
- `INSERT`, `SELECT`, `UPDATE`
- `JOIN` between related tables
- Transactions
- Parameterized queries to prevent SQL injection

## Future Improvements

- Due dates for issued items
- Search by component name
- Graphical interface

## Author

Suwetha S