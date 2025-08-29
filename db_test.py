import psycopg2

# Connect to PostgreSQL
conn = psycopg2.connect(
    dbname="postgres",
    user="postgres",
    password="Sachin@1120",  # replace with your pgAdmin password
    host="localhost",
    port="5432",
)

cur = conn.cursor()
cur.execute("SELECT version();")
print("Connected to:", cur.fetchone())

cur.close()
conn.close()
