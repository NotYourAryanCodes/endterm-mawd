import sqlite3

con = sqlite3.connect("college.db")
cursor = con.cursor()

cursor.execute("""
SELECT city, COUNT(*), AVG(marks)
FROM students
GROUP BY city
ORDER BY AVG(marks) DESC
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

con.close()
#output
# ('Pali', 2, 90.5)
# ('Udaipur', 1, 67.0)
# ('Jaipur', 2, 54.0)
# ('Jodhpur', 1, 45.0)