
import streamlit as st
from datetime import datetime


# --------------------------------
# 1. INITIALIZE DEMO STORAGE
# --------------------------------

def create_database():

    if "demo_students" not in st.session_state:
        st.session_state.demo_students = []

    if "demo_assessments" not in st.session_state:
        st.session_state.demo_assessments = []

    if "next_student_id" not in st.session_state:
        st.session_state.next_student_id = 1

    if "next_assessment_id" not in st.session_state:
        st.session_state.next_assessment_id = 1


# --------------------------------
# 2. SAVE STUDENT PROFILE
# --------------------------------

def save_student(name, student_class, board, subjects):

    student_id = st.session_state.next_student_id

    student = (
        student_id,
        name,
        student_class,
        board,
        ",".join(subjects)
    )

    st.session_state.demo_students.append(student)

    st.session_state.next_student_id += 1

    return student_id


# --------------------------------
# 3. UPDATE STUDENT PROFILE
# --------------------------------

def update_student(student_id, name, student_class, board, subjects):

    updated_students = []

    for student in st.session_state.demo_students:

        if student[0] == student_id:

            updated_student = (
                student_id,
                name,
                student_class,
                board,
                ",".join(subjects)
            )

            updated_students.append(updated_student)

        else:

            updated_students.append(student)

    st.session_state.demo_students = updated_students


# --------------------------------
# 4. DELETE STUDENT PROFILE
# --------------------------------

def delete_student(student_id):

    st.session_state.demo_students = [
        student
        for student in st.session_state.demo_students
        if student[0] != student_id
    ]

    st.session_state.demo_assessments = [
        record
        for record in st.session_state.demo_assessments
        if record[1] != student_id
    ]


# --------------------------------
# 5. RETRIEVE STUDENT PROFILES
# --------------------------------

def get_students():

    return st.session_state.demo_students


# --------------------------------
# 6. SAVE ASSESSMENT RESULTS
# --------------------------------

def save_assessment(student_id, results):

    for subject, values in results.items():

        assessment = (

            st.session_state.next_assessment_id,

            student_id,

            subject,

            values["Marks_Obtained"],

            values["Maximum_Marks"],

            values["Percentage"],

            values["Normalized_Score"],

            datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        )

        st.session_state.demo_assessments.append(assessment)

        st.session_state.next_assessment_id += 1


# --------------------------------
# 7. RETRIEVE ASSESSMENT RESULTS
# --------------------------------

def get_assessments(student_id):

    assessments = [

        record
        for record in st.session_state.demo_assessments
        if record[1] == student_id

    ]

    return sorted(
        assessments,
        key=lambda record: record[0],
        reverse=True
    )


# --------------------------------
# 8. INITIALIZE DEMO STORAGE
# --------------------------------

create_database()
