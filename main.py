import sqlite3

conn=sqlite3.connect("phonebook.db")

cursor=conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS user(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    family TEXT NOT NULL,
    phone TEXT NOT NULL 
    )
""")

# cursor.execute("""
# INSERT INTO user(name,family,phone)
# VALUES (?,?,?)
# """,("zahra","jafari","0912100100"))

# cursor.execute("SELECT * FROM user where id=?",(2,))

# row=cursor.fetchone()

# print(f"ID: {row[0]}")
# print(f"Name: {row[1]}")
# print(f"Family: {row[2]}")
# print(f"Phone: {row[3]}")
# print("------------------")


# cursor.execute("""
# UPDATE user
# SET name=?,
#     family=?,
#     phone=?
# WHERE id=? 
# """,("sara","javadi","0914123321",2))

cursor.execute("""
DELETE FROM user
WHERE id=?
""",(2,))

conn.commit()
print("Delete Successfully.")
conn.close()