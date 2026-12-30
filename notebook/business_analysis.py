import mysql.connector
from getpass import getpass

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass("Enter your MySQL password: "),
    database="superstore"
)

cursor = connection.cursor()

try:
    print("Connected to MySQL!")

    # Total sales, profit, and orders
    cursor.execute("""
        SELECT
            SUM(CAST(Sales AS DECIMAL(30, 10))),
            SUM(CAST(Profit AS DECIMAL(30, 10))),
            COUNT(DISTINCT `Order ID`)
        FROM superstore_python
    """)

    sales, profit, orders = cursor.fetchone()

    print(f"Total Sales: {sales:,.2f}")
    print(f"Total Profit: {profit:,.2f}")
    print(f"Total Orders: {orders:,}")

    # Sales and profit by category
    cursor.execute("""
        SELECT
            Category,
            SUM(CAST(Sales AS DECIMAL(30, 10))),
            SUM(CAST(Profit AS DECIMAL(30, 10)))
        FROM superstore_python
        GROUP BY Category
        ORDER BY SUM(CAST(Profit AS DECIMAL(30, 10))) DESC
    """)

    print("\nSales and profit by category:")
    for category, sales, profit in cursor.fetchall():
        print(f"{category}: Sales {sales:,.2f} | Profit {profit:,.2f}")

    # Find the exact subcategory column name
    cursor.execute("SHOW COLUMNS FROM superstore_python")
    columns = [row[0] for row in cursor.fetchall()]

    subcategory_column = next(
        (
            name for name in columns
            if name.lower().replace(" ", "").replace("-", "").replace("_", "")
            == "subcategory"
        ),
        None
    )

    if subcategory_column is None:
        print("\nCould not find the subcategory column.")
        print("Available columns:", columns)
    else:
        # Find subcategories with a negative total profit
        cursor.execute(f"""
            SELECT
                `{subcategory_column}`,
                SUM(CAST(Profit AS DECIMAL(30, 10))) AS total_profit
            FROM superstore_python
            GROUP BY `{subcategory_column}`
            HAVING total_profit < 0
            ORDER BY total_profit ASC
        """)

        print("\nLoss-making subcategories:")
        for subcategory, profit in cursor.fetchall():
            print(f"{subcategory}: Loss {abs(profit):,.2f}")

    # Profit margin by category
    cursor.execute("""
        SELECT
            Category,
            100 * SUM(CAST(Profit AS DECIMAL(30, 10)))
                / NULLIF(SUM(CAST(Sales AS DECIMAL(30, 10))), 0)
        FROM superstore_python
        GROUP BY Category
        ORDER BY 2 DESC
    """)

    print("\nProfit margin by category:")
    for category, margin in cursor.fetchall():
        if margin is not None:
            print(f"{category}: {margin:.2f}%")
        else:
            print(f"{category}: N/A")




finally:
    cursor.close()
    connection.close()