import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from getpass import getpass

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass("Enter your MySQL password: "),
    database="superstore"
)

# Load data
query = """
SELECT
    Category,
    SUM(CAST(Sales AS DECIMAL(30, 10))) AS Total_Sales,
    SUM(CAST(Profit AS DECIMAL(30, 10))) AS Total_Profit
FROM superstore_python
GROUP BY Category
"""

df = pd.read_sql(query, connection)
connection.close()

# Create sales visualization
plt.figure(figsize=(9, 5))
sns.barplot(data=df, x="Category", y="Total_Sales")

plt.title("Sales Performance by Category")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.tight_layout()

plt.savefig("data/sales_by_category.png", dpi=300)
plt.show()


# Create profit visualization
plt.figure(figsize=(9, 5))
sns.barplot(data=df, x="Category", y="Total_Profit")

plt.title("Profit Performance by Category")
plt.xlabel("Product Category")
plt.ylabel("Total Profit")
plt.tight_layout()

plt.savefig("data/profit_by_category.png", dpi=300)
plt.show()