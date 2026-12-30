import csv
from pathlib import Path
from getpass import getpass
import mysql.connector

csv_path = Path(__file__).resolve().parents[1] / "data" / "Superstore_ready.csv"

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass("Enter your MySQL password: "),
    database="superstore"
)

cursor = connection.cursor()
cursor.execute("SHOW TABLES LIKE 'superstore_python'")
if cursor.fetchone():
    print("Table already exists. Nothing was changed.")
else:
    with csv_path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)
        columns = next(reader)
        rows = list(reader)

    def quote(name):
        return "`" + name.replace("`", "``") + "`"

    definitions = ", ".join(f"{quote(col)} TEXT" for col in columns)
    cursor.execute(f"CREATE TABLE superstore_python ({definitions})")

    placeholders = ", ".join(["%s"] * len(columns))
    cursor.executemany(
        f"INSERT INTO superstore_python VALUES ({placeholders})", rows
    )
    connection.commit()

    cursor.execute("SELECT COUNT(*) FROM superstore_python")
    print("Rows in CSV:", len(rows))
    print("Rows in MySQL:", cursor.fetchone()[0])

cursor.close()
connection.close()