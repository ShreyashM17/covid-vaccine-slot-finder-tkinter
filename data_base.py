import sqlite3
r = sqlite3.connect("User_data.db")
cursor = r.cursor()
cursor.execute("Select * From User_information ")
a = cursor.fetchall()
print(a)
r.commit()
