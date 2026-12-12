import sqlite3

db = sqlite3.connect("inventory.db")
db.executescript("""
CREATE TABLE IF NOT EXISTS components (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    quantity INTEGER CHECK (quantity >= 0)
);
CREATE TABLE IF NOT EXISTS issues (
    id INTEGER PRIMARY KEY,
    component_id INTEGER REFERENCES components(id),
    student TEXT,
    qty INTEGER,
    returned INTEGER DEFAULT 0
);
""")


def show(query):
    rows = db.execute(query).fetchall()
    for row in rows:
        print(*row, sep=" | ")
    if not rows:
        print("No records.")


def add():
    name = input("Component name: ")
    qty = int(input("Quantity: "))
    with db:
        db.execute("INSERT INTO components (name, quantity) VALUES (?, ?)", (name, qty))
    print("Added.")


def issue():
    cid = int(input("Component ID: "))
    student = input("Student name: ")
    qty = int(input("Quantity: "))
    if qty <= 0:
        print("Quantity must be positive.")
        return
    with db:
        cur = db.execute(
            "UPDATE components SET quantity = quantity - ? WHERE id = ? AND quantity >= ?",
            (qty, cid, qty))
        if cur.rowcount == 0:
            print("Wrong ID or not enough stock.")
            return
        db.execute("INSERT INTO issues (component_id, student, qty) VALUES (?, ?, ?)",
                   (cid, student, qty))
    print("Issued.")


def give_back():
    iid = int(input("Issue ID: "))
    row = db.execute("SELECT component_id, qty FROM issues WHERE id = ? AND returned = 0",
                     (iid,)).fetchone()
    if row is None:
        print("No open issue with that ID.")
        return
    with db:
        db.execute("UPDATE issues SET returned = 1 WHERE id = ?", (iid,))
        db.execute("UPDATE components SET quantity = quantity + ? WHERE id = ?", (row[1], row[0]))
    print("Returned.")


while True:
    print("\n1.Add  2.Stock  3.Issue  4.Return  5.Pending  0.Exit")
    choice = input("Choice: ")
    try:
        if choice == "1":
            add()
        elif choice == "2":
            show("SELECT id, name, quantity FROM components")
        elif choice == "3":
            issue()
        elif choice == "4":
            give_back()
        elif choice == "5":
            show("""SELECT i.id, i.student, c.name, i.qty FROM issues i
                    JOIN components c ON c.id = i.component_id WHERE i.returned = 0""")
        elif choice == "0":
            break
    except ValueError:
        print("Please enter a number.")

db.close()
