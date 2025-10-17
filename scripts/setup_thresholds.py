import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    port=3307,                 # your mapped Docker port
    user="adaptive_user",       # your MySQL user
    password="Adaptive123",     # your MySQL user password
    database="adaptive_db"
)

cursor = conn.cursor()

# Step 1: Create the table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS thresholds (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    value FLOAT NOT NULL
)
""")

# Step 2: Insert sample data
cursor.execute("DELETE FROM thresholds")  # optional: clear table first
cursor.executemany(
    "INSERT INTO thresholds (name, value) VALUES (%s, %s)",
    [
        ("temperature", 75.0),
        ("humidity", 60.0),
        ("pressure", 101.3)
    ]
)

conn.commit()
print("Thresholds table created and sample data inserted!")

# Step 3: Verify by fetching data
cursor.execute("SELECT * FROM thresholds")
rows = cursor.fetchall()
for row in rows:
    print(row)

cursor.close()
conn.close()
