import sqlite3

db = sqlite3.connect('Students.db')
cursor = db.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute("DROP TABLE IF EXISTS grades;")
cursor.execute("DROP TABLE IF EXISTS registered_courses;")
cursor.execute("DROP TABLE IF EXISTS student;")

cursor.execute("""
CREATE TABLE student (
    student_id INT PRIMARY KEY,
    name TEXT NOT NULL,
    age INT
)
""")

cursor.execute("""
CREATE TABLE registered_courses (
    course_id INT,
    student_id INT,
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES student(student_id)
)
""")

cursor.execute("""
CREATE TABLE grades (
    student_id INT,
    course_id INT,
    grade REAL,
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES student(student_id)
)
""")

students = [
    (1, 'Alice', 19),
    (2, 'Bob', 20),
    (3, 'Charlie', 18)
]
cursor.executemany("INSERT INTO student VALUES (?, ?, ?)", students)
db.commit()

Courses = [
    (210, 1),
    (350, 2),
    (340, 2),
    (210, 2),
    (350, 3),
    (321, 3)
]
cursor.executemany("INSERT INTO registered_courses VALUES (?, ?)", Courses)
db.commit()

Grades = [
    (1, 210, 3.3),
    (2, 350, 4.0),
    (2, 340, 3.7),
    (2, 210, 4.0),
    (3, 350, 3.3),
    (3, 321, 3.7)
]
cursor.executemany("INSERT INTO grades VALUES (?, ?, ?)", Grades)
db.commit()

cursor.execute("""
SELECT student_id, course_id, grade
FROM (
  SELECT student_id, course_id, grade,
         MAX(grade) OVER (PARTITION BY student_id) AS max_grade
  FROM grades
) t
WHERE grade = max_grade
ORDER BY student_id, course_id;
""")
max_rows = cursor.fetchall()
print("Max grade per student (student_id, course_id, grade):")
for r in max_rows:
    print(r)

cursor.execute("""
SELECT student_id, AVG(grade) AS avg_grade
FROM grades
GROUP BY student_id
ORDER BY student_id;
""")
avg_rows = cursor.fetchall()
print("\nAverage grade per student (student_id, avg_grade):")
for r in avg_rows:
    print(r)

db.close()