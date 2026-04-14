# import psycopg2




# cur.execute(
#     """
#     CREATE TABLE ishchilar(
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100)
#     )

#     """
# )
# print("👌")

# cur.execute(
#     """
#     CREATE TABLE lavozim(
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100)
#     )

#     """
# )
# print("👌")


# cur.execute(
#     """
#     CREATE TABLE Compexs(
#     ishchilar_id  INTEGER,
#     lavozim_id INTEGER
#     )

#     """
# )
# print("👌")

# N1
# cur.execute(
#     "INSERT INTO ishchilar(name) VALUES ('ulugbek')"
# )
# print("Ishchi qo'shildi")

# N2
# cur.execute(
#     "INSERT INTO ishchilar(name) VALUES ('Yoqubboy')"
# )
# print("Ishchi qo'shildi")

# N3
# cur.execute(
#     "INSERT INTO ishchilar(name) VALUES ('valijon')"
# )
# print("Ishchi qo'shildi")

# Lavozim Taqsimlash Bo'limi


# N1
# cur.execute(
#     "INSERT INTO lavozim(name) VALUES ('Boshliq')"
# )
# print("Lavozim qo'shildi")

# N2
# cur.execute(
#     "INSERT INTO lavozim(name) VALUES ('Ishchi')"
# )
# print("Lavozim qo'shildi")

# N3
# cur.execute(
#     "INSERT INTO lavozim(name) VALUES ('Nazoratchi')"
# )
# print("Lavozim qo'shildi")


# cur.execute(
#     "INSERT INTO Compexs(ishchilar_id,lavozim_id) VALUES (1,1),(1,2),(2,3)"
# )


# cur.execute(
#     "SELECT ishchilar.name ,lavozim.name FROM Compexs JOIN ishchilar ON ishchilar.id =Compexs.ishchilar_id JOIN lavozim ON lavozim.id = Compexs.lavozim_id "
# )
# rows = cur.fetchall()
# for row in rows:
#     print(row)