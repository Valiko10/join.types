import psycopg2 

def db_connect():
    conn = psycopg2.connect(
        host = "localhost",
        database = "jointypes",
        user = "postgres",
        password =  "yangiobod84"
    )
    return conn



conn  = db_connect()
cur = conn.cursor()
conn.autocommit = True

# cur.execute(
#     "CREATE DATABASE jointypes"
# )
# print("👌")






# cur.execute(
#     """
#     CREATE TABLE leftjoin(
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100)
#     )
#     """
# )
# print("👌")

# cur.execute(
#     """
#     CREATE TABLE jobs(
#     id SERIAL PRIMARY KEY,
#     title VARCHAR(100)
#     )
#     """
# )
# print("👌")

# cur.execute(
#     "INSERT INTO jobs(title) VALUES('dasturchi')"
# )
# print("👌")

# cur.execute(
#     "INSERT INTO worker(name) VALUES('Ulugbek')"
# )
# print("👌")

# cur.execute(
#     "SELECT worker.name , jobs.title FROM worker LEFT JOIN jobs ON worker.id = jobs.id"
# )
# rows = cur.fetchall()
# for row in rows:
#     print(row)

# cur.execute(
#     "SELECT * FROM worker"
# )
