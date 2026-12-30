import mysql.connector
from getpass import getpass

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass("Enter your MySQL password: "),
    database="superstore"
)

cursor = connection.cursor()

# Overall business performance
cursor.execute("""
SELECT
    SUM(CAST(Sales AS DECIMAL(30,10))),
    SUM(CAST(Profit AS DECIMAL(30,10))),
    COUNT(DISTINCT `Order ID`)
FROM superstore_python
""")

total_sales, total_profit, total_orders = cursor.fetchone()

# Category performance
cursor.execute("""
SELECT
    Category,
    SUM(CAST(Sales AS DECIMAL(30,10))),
    SUM(CAST(Profit AS DECIMAL(30,10)))
FROM superstore_python
GROUP BY Category
ORDER BY SUM(CAST(Profit AS DECIMAL(30,10))) DESC
""")

categories = cursor.fetchall()

# Loss-making subcategories
cursor.execute("""
SELECT
    `Sub-Category`,
    SUM(CAST(Profit AS DECIMAL(30,10)))
FROM superstore_python
GROUP BY `Sub-Category`
HAVING SUM(CAST(Profit AS DECIMAL(30,10))) < 0
ORDER BY SUM(CAST(Profit AS DECIMAL(30,10)))
""")

loss_products = cursor.fetchall()

# Generate business report
report = []

report.append("BUSINESS INTELLIGENCE REPORT")
report.append("=" * 40)

report.append(f"\nTotal Sales: {total_sales:,.2f}")
report.append(f"Total Profit: {total_profit:,.2f}")
report.append(f"Total Orders: {total_orders:,}")

report.append("\nCATEGORY PERFORMANCE")

for category, sales, profit in categories:
    report.append(
        f"{category}: Sales = {sales:,.2f}, Profit = {profit:,.2f}"
    )

report.append("\nLOSS-MAKING SUBCATEGORIES")

for product, profit in loss_products:
    report.append(f"{product}: Loss = {abs(profit):,.2f}")

report.append("\nBUSINESS RECOMMENDATIONS")

report.append("1. Focus on profitable product categories.")
report.append("2. Investigate loss-making subcategories.")
report.append("3. Review pricing and discount strategies.")
report.append("4. Improve operational cost management.")

final_report = "\n".join(report)

print("\n" + final_report)

# Save report
with open("data/ai_business_insights.txt", "w") as file:
    file.write(final_report)

cursor.close()
connection.close()

print("\nUpdated business report saved successfully!")