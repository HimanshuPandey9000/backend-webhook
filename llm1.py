import psycopg2

# Connection parameters
conn = psycopg2.connect(
    dbname="papi",
    user="postgres",
    password="123456",
    host="localhost",   # or the RDS/remote host
    port="5432"         # default PostgreSQL port
)

# Create a cursor
cur = conn.cursor()

# Execute a query
cur.execute("SELECT * FROM users;")

# Fetch all rows
rows = cur.fetchall()

# Print rows
for row in rows:
    print(row)

# Close connection
cur.close()
conn.close()
