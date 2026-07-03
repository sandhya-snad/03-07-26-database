import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="student_db",
    user="postgres",
    password="snad123"
)

print("Connected Successfully!")

conn.close()


import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="student_db",
    user="postgres",
    password="snad123"
)

cur = conn.cursor()

cur.execute("SELECT * FROM student")

rows = cur.fetchall()

for row in rows:
    print(row)

cur.close()
conn.close()


import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="student_db",
    user="postgres",
    password="snad123"
)

cur = conn.cursor()

cur.execute("""
INSERT INTO student
(first_name, last_name, gender, age, department, email, phone, city, marks)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
""",
('Riya', 'Verma', 'F', 20, 'CSE',
 'riya@gmail.com', '9876500000',
 'Delhi', 89.5))

conn.commit()

print("Record Inserted Successfully!")

cur.close()
conn.close()



