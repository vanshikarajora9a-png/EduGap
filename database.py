
import sqlite3

# --------------------------------
# 1. CREATE DATABASE AND TABLES
# --------------------------------

def create_database():

    connection = sqlite3.connect("edugap.db")

    cursor = connection.cursor()

    # STUDENT TABLE

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (

        student_id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT NOT NULL,

        student_class TEXT NOT NULL,

        board TEXT NOT NULL,

        subjects TEXT NOT NULL

    )
    """)

    # ASSESSMENT TABLE

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS assessments (

        assessment_id INTEGER PRIMARY KEY AUTOINCREMENT,

        student_id INTEGER NOT NULL,

        subject TEXT NOT NULL,

        marks_obtained REAL NOT NULL,

        maximum_marks REAL NOT NULL,

        percentage REAL NOT NULL,

        normalized_score REAL NOT NULL,

        assessment_date TEXT DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY (student_id)
        REFERENCES students(student_id)

    )
    """)

    connection.commit()
    connection.close()

    print("EduGap database created successfully!")


# --------------------------------
# 2. SAVE STUDENT PROFILE
# --------------------------------

def save_student(name, student_class, board, subjects):

    connection = sqlite3.connect("edugap.db")

    cursor = connection.cursor()

    subjects_text = ",".join(subjects)

    cursor.execute("""
    INSERT INTO students
    (name, student_class, board, subjects)
    VALUES (?, ?, ?, ?)
    """, (name, student_class, board, subjects_text))

    student_id = cursor.lastrowid

    connection.commit()
    connection.close()

    print("Student profile saved successfully!")

    return student_id


# --------------------------------
# 3. UPDATE STUDENT PROFILE
# --------------------------------

def update_student(student_id, name, student_class, board, subjects):

    connection = sqlite3.connect("edugap.db")

    cursor = connection.cursor()

    subjects_text = ",".join(subjects)

    cursor.execute("""
    UPDATE students
    SET name = ?,
        student_class = ?,
        board = ?,
        subjects = ?
    WHERE student_id = ?
    """, (
        name,
        student_class,
        board,
        subjects_text,
        student_id
    ))

    connection.commit()
    connection.close()

    print("Student profile updated successfully!")


# --------------------------------
# 4. DELETE STUDENT PROFILE
# --------------------------------
def delete_student(student_id):

    connection = sqlite3.connect("edugap.db")
    cursor = connection.cursor()

    # Delete the student's assessment history first
    cursor.execute(
        "DELETE FROM assessments WHERE student_id = ?",
        (student_id,)
    )

    # Then delete the student profile
    cursor.execute(
        "DELETE FROM students WHERE student_id = ?",
        (student_id,)
    )

    connection.commit()
    connection.close()

    print("Student profile and assessment history deleted successfully!")



# --------------------------------
# 5. RETRIEVE STUDENT PROFILES
# --------------------------------

def get_students():

    connection = sqlite3.connect("edugap.db")

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    connection.close()

    return students


# --------------------------------
# 6. SAVE ASSESSMENT RESULTS
# --------------------------------

def save_assessment(student_id, results):

    connection = sqlite3.connect("edugap.db")

    cursor = connection.cursor()

    for subject, values in results.items():

        cursor.execute("""
        INSERT INTO assessments
        (
            student_id,
            subject,
            marks_obtained,
            maximum_marks,
            percentage,
            normalized_score
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            student_id,
            subject,
            values["Marks_Obtained"],
            values["Maximum_Marks"],
            values["Percentage"],
            values["Normalized_Score"]
        ))

    connection.commit()
    connection.close()

    print("Assessment results saved successfully!")


# --------------------------------
# 7. RETRIEVE ASSESSMENT RESULTS
# --------------------------------

def get_assessments(student_id):

    connection = sqlite3.connect("edugap.db")

    cursor = connection.cursor()

    cursor.execute("""
    SELECT *
    FROM assessments
    WHERE student_id = ?
    ORDER BY assessment_date DESC
    """, (student_id,))

    assessments = cursor.fetchall()

    connection.close()

    return assessments


# --------------------------------
# 8. INITIALIZE DATABASE
# --------------------------------

create_database()
