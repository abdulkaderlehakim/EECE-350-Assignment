import sqlite3

db = sqlite3.connect("students.db")
db.execute("PRAGMA foreign_keys=on")
c = db.cursor()

c.execute("DROP TABLE IF EXISTS grades")
c.execute("DROP TABLE IF EXISTS registered_courses")
c.execute("DROP TABLE IF EXISTS student")

c.execute("""
CREATE TABLE student(
    studentID INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER NOT NULL
)
""")

c.execute("""
CREATE TABLE registered_courses(
    studentID INTEGER NOT NULL,
    courseID INTEGER NOT NULL,
    PRIMARY KEY(studentID, courseID),
    FOREIGN KEY(studentID) REFERENCES student(studentID)
)
""")

c.execute("""
CREATE TABLE grades(
    studentID INTEGER NOT NULL,
    courseID INTEGER NOT NULL,
    grade REAL NOT NULL,
    PRIMARY KEY(studentID, courseID),
    FOREIGN KEY(studentID) REFERENCES student(studentID)
)
""")

c.execute("INSERT INTO student VALUES (1, 'Abed', 20)")
c.execute("INSERT INTO student VALUES (2, 'Ibrahim', 21)")
c.execute("INSERT INTO student VALUES (3, 'Khaled', 19)")

c.execute("INSERT INTO registered_courses VALUES (1, 101)")
c.execute("INSERT INTO registered_courses VALUES (1, 102)")
c.execute("INSERT INTO registered_courses VALUES (2, 101)")
c.execute("INSERT INTO registered_courses VALUES (2, 103)")
c.execute("INSERT INTO registered_courses VALUES (3, 102)")
c.execute("INSERT INTO registered_courses VALUES (3, 103)")

c.execute("INSERT INTO grades VALUES (1, 101, 88)")
c.execute("INSERT INTO grades VALUES (1, 102, 92)")
c.execute("INSERT INTO grades VALUES (2, 101, 95)")
c.execute("INSERT INTO grades VALUES (2, 103, 78)")
c.execute("INSERT INTO grades VALUES (3, 102, 84)")
c.execute("INSERT INTO grades VALUES (3, 103, 84)")

db.commit()

c.execute("""
SELECT g.studentID, g.courseID, g.grade
FROM grades g
JOIN (
    SELECT studentID, MAX(grade) AS m
    FROM grades
    GROUP BY studentID
) x
ON g.studentID = x.studentID AND g.grade = x.m
ORDER BY g.studentID
""")
print(c.fetchall())

c.execute("""
SELECT studentID, AVG(grade)
FROM grades
GROUP BY studentID
ORDER BY studentID
""")
print(c.fetchall())

db.close()