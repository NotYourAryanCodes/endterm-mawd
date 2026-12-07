import sqlite3

con = sqlite3.connect("college.db")
cursor = con.cursor()

name = "a"

cursor.execute(
    "SELECT name, city FROM students WHERE name LIKE ?",
    ("%" + name + "%",)
)

rows = cursor.fetchall()

for row in rows:
    print(row)

con.close()
#output
# ('Aman', 'Jaipur')
# ('Priya', 'Pali')
# ('Rahul', 'Jodhpur')
# ('Sneha', 'Pali')
# ('Karan', 'Jaipur')
# ('Vikram', 'Udaipur')