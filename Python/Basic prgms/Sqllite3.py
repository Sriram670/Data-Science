#student db
"""import sqlite3
conn=sqlite3.connect('Student.db')
cursor=conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT NOT NULL,age INTEGER NOT NULL)")
cursor.execute("INSERT INTO students (name, age) VALUES (?, ?)", ("Alice", 20))
cursor.execute("INSERT INTO students (name, age) VALUES (?, ?)", ("Bob", 22))
conn.commit()
cursor.execute("Select * from students")
rows=cursor.fetchall()
print("📚 Student Records:")
for row in rows:
    print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}")
conn.close()"""

#Employee db
import sqlite3
conn=sqlite3.connect('Employee.db')
cursor=conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS Employee(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT NOT NULL,Department TEXT NOT NULL)")
cursor.execute("INSERT INTO Employee (name, Department) VALUES (?, ?)", ("Sriram", "HR"))
cursor.execute("INSERT INTO Employee (name, Department) VALUES (?, ?)", ("Charles", "Finance"))
conn.commit()
cursor.execute("Select * from Employee")
rows=cursor.fetchall()
print("Employee Records:")
for row in rows:
    print(f"ID:{row[0]}, Name:{row[1]}, Department:{row[2]}")
conn.close()
