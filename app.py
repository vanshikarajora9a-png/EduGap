import streamlit as st

from database import (
    create_database,
    save_student,
    get_students,
    update_student,
    delete_student,
    save_assessment,
    get_assessments
)

from analysis_engine import generate_student_insights


# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="EduGap | Learn Better",
    page_icon="📚",
    layout="wide"
)
# Initialize demo storage
create_database()


# --------------------------------
# 2. INITIALIZE SESSION STATE
# --------------------------------

if "student_profile" not in st.session_state:
    st.session_state.student_profile = None

if "assessment_results" not in st.session_state:
    st.session_state.assessment_results = None


# --------------------------------
# 3. CUSTOM DESIGN
# --------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F6F8FC;
}

.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #243B73;
}

.subtitle {
    font-size: 18px;
    color: #64748B;
}

.welcome-card {
    background: linear-gradient(120deg, #E8EEFF, #F0EAFE);
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.section-title {
    color: #243B73;
    font-size: 25px;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# 4. SIDEBAR NAVIGATION
# --------------------------------

st.sidebar.title("📚 EduGap")
st.sidebar.caption("Your personal learning companion")

page = st.sidebar.radio(
    "NAVIGATION",
    ["Home", "Student Analysis", "About EduGap"]
)

st.sidebar.divider()

st.sidebar.info(
    "Learn at your pace. "
    "Understand your progress. "
    "Keep improving."
)


# --------------------------------
# 5. HOME PAGE
# --------------------------------

if page == "Home":

    st.markdown(
        '<div class="welcome-card">'
        '<div class="main-title">Welcome to EduGap! 👋</div>'
        '<div class="subtitle">'
        'Your learning journey deserves more than just marks.'
        '</div></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">'
        'Discover your learning potential</div>',
        unsafe_allow_html=True
    )

    st.write(
        "EduGap helps you understand your academic performance, "
        "identify learning gaps, and discover ways to improve."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 📊")
        st.subheader("Understand")
        st.write(
            "Explore your subject-wise performance "
            "and discover your strengths."
        )

    with col2:
        st.markdown("### 🎯")
        st.subheader("Identify")
        st.write(
            "Recognize learning gaps and understand "
            "the types of errors you make."
        )

    with col3:
        st.markdown("### 🚀")
        st.subheader("Improve")
        st.write(
            "Receive personalized recommendations "
            "to guide your learning."
        )

    st.divider()

    st.markdown(
        '<div class="section-title">'
        'Your learning journey starts here!</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Ready to understand your learning better? "
        "Visit Student Analysis to get started."
    )


# --------------------------------
# 6. STUDENT ANALYSIS PAGE
# --------------------------------

elif page == "Student Analysis":

    st.title("📊 Student Analysis")

    st.write(
        "Enter your information and assessment marks "
        "to begin your learning analysis."
    )

    # --------------------------------
    # STUDENT INFORMATION FORM
    # --------------------------------

    st.divider()
    st.subheader("👤 Student Information")

    with st.form("student_information_form"):

        student_name = st.text_input(
            "Your Full Name",
            placeholder="Enter your name"
        )

        student_class = st.selectbox(
            "Select Your Class",
            ["6", "7", "8", "9", "10", "11", "12"]
        )

        board = st.selectbox(
            "Select Your Board",
            ["CBSE", "ICSE", "State Board", "Other"]
        )

        subjects = st.multiselect(
            "Select Your Subjects",
            [
                "Physics",
                "Chemistry",
                "Mathematics",
                "Biology"
            ]
        )

        submitted = st.form_submit_button(
            "Save My Information",
            type="primary"
        )

    # --------------------------------
    # SAVE STUDENT INFORMATION
    # --------------------------------

    if submitted:

        if student_name.strip() == "":
            st.error("Please enter your name.")

        elif len(subjects) == 0:
            st.error("Please select at least one subject.")

        else:

            student_id = save_student(
                student_name.strip(),
                student_class,
                board,
                subjects
            )

            st.session_state.student_profile = {
                "Student_ID": student_id,
                "Name": student_name.strip(),
                "Class": student_class,
                "Board": board,
                "Subjects": subjects
            }

            st.session_state.assessment_results = None

            st.success("Student information saved for this demo session!")

    # --------------------------------
    # PREVIOUSLY REGISTERED STUDENTS
    # --------------------------------

    st.divider()
    st.subheader("📚 Previously Registered Students")

    saved_students = get_students()

    if saved_students:

        for student in saved_students:

            st.write("Student ID:", student[0])
            st.write("Name:", student[1])
            st.write("Class:", student[2])
            st.write("Board:", student[3])
            st.write("Subjects:", student[4])

            st.divider()

    else:

        st.info("No registered students found yet.")

    # --------------------------------
    # SELECT AN EXISTING STUDENT
    # --------------------------------

    if saved_students:

        st.subheader("🔍 Select Your Existing Profile")

        selected_student = st.selectbox(
            "Choose your student profile",
            saved_students,
            format_func=lambda student: (
                f"{student[1]} (Student ID: {student[0]})"
            ),
            key="student_selector"
        )

        if st.button("Load My Profile", type="primary"):

            st.session_state.student_profile = {
                "Student_ID": selected_student[0],
                "Name": selected_student[1],
                "Class": selected_student[2],
                "Board": selected_student[3],
                "Subjects": selected_student[4].split(",")
            }

            st.session_state.assessment_results = None

            st.success("Your existing profile has been loaded!")

    # --------------------------------
    # ACTIVE STUDENT PROFILE
    # --------------------------------

    if st.session_state.student_profile is not None:

        current_profile = st.session_state.student_profile

        # --------------------------------
        # UPDATE EXISTING STUDENT PROFILE
        # --------------------------------

        st.divider()
        st.subheader("✏️ Update Your Profile")

        with st.form("update_profile_form"):

            updated_name = st.text_input(
                "Student Name",
                value=current_profile["Name"]
            )

            class_options = [str(i) for i in range(6, 13)]

            updated_class = st.selectbox(
                "Select Class",
                class_options,
                index=class_options.index(
                    str(current_profile["Class"])
                )
            )

            board_options = [
                "CBSE",
                "ICSE",
                "State Board",
                "Other"
            ]

            updated_board = st.selectbox(
                "Select Board",
                board_options,
                index=board_options.index(
                    current_profile["Board"]
                )
            )

            updated_subjects = st.multiselect(
                "Select Subjects",
                [
                    "Physics",
                    "Chemistry",
                    "Mathematics",
                    "Biology"
                ],
                default=current_profile["Subjects"]
            )

            update_button = st.form_submit_button(
                "Save Profile Changes"
            )

        if update_button:

            if updated_name.strip() and updated_subjects:

                update_student(
                    current_profile["Student_ID"],
                    updated_name.strip(),
                    updated_class,
                    updated_board,
                    updated_subjects
                )

                st.session_state.student_profile = {
                    "Student_ID": current_profile["Student_ID"],
                    "Name": updated_name.strip(),
                    "Class": updated_class,
                    "Board": updated_board,
                    "Subjects": updated_subjects
                }

                st.session_state.assessment_results = None

                st.success("Your profile has been updated!")

            else:

                st.warning(
                    "Please enter your name and select at least one subject."
                )

        # --------------------------------
        # DELETE STUDENT PROFILE
        # --------------------------------

        st.divider()
        st.subheader("🗑️ Delete Student Profile")

        confirm_delete = st.checkbox(
            "I understand that deleting my profile is permanent."
        )

        if st.button("Delete My Profile", type="secondary"):

            if confirm_delete:

                student_id = current_profile["Student_ID"]

                delete_student(student_id)

                st.session_state.student_profile = None
                st.session_state.assessment_results = None

                st.success("Student profile deleted successfully!")

                st.rerun()

            else:

                st.warning(
                    "Please confirm before deleting your profile."
                )

        # --------------------------------
        # DISPLAY CURRENT STUDENT PROFILE
        # --------------------------------

        profile = st.session_state.student_profile

        st.divider()
        st.subheader("Your Saved Profile")

        st.write("Name:", profile["Name"])
        st.write("Class:", profile["Class"])
        st.write("Board:", profile["Board"])
        st.write("Subjects:", ", ".join(profile["Subjects"]))

        # --------------------------------
        # ACADEMIC ASSESSMENT FORM
        # --------------------------------

        st.divider()
        st.subheader("📝 Academic Assessment")

        st.write(
            "Enter the marks obtained and maximum marks "
            "for each selected subject."
        )

        assessment_inputs = {}

        with st.form("assessment_form"):

            for subject in profile["Subjects"]:

                st.write(f"### {subject}")

                maximum = st.number_input(
                    f"{subject}: Maximum Marks",
                    min_value=1,
                    max_value=1000,
                    value=80,
                    key=f"{subject}_maximum"
                )

                obtained = st.number_input(
                    f"{subject}: Marks Obtained",
                    min_value=0.0,
                    max_value=float(maximum),
                    value=None,
                    step=0.5,
                    key=f"{subject}_obtained"
                )

                assessment_inputs[subject] = {
                    "Maximum": maximum,
                    "Obtained": obtained
                }

            assessment_submitted = st.form_submit_button(
                "Submit Assessment",
                type="primary"
            )

        # --------------------------------
        # VALIDATE AND SAVE ASSESSMENT
        # --------------------------------

        if assessment_submitted:

            incomplete = any(
                values["Obtained"] is None
                for values in assessment_inputs.values()
            )

            if incomplete:

                st.error(
                    "Please enter marks for every selected subject."
                )

            else:

                results = {}

                for subject, values in assessment_inputs.items():

                    obtained = values["Obtained"]
                    maximum = values["Maximum"]

                    percentage = (
                        obtained / maximum
                    ) * 100

                    normalized_score = (
                        obtained / maximum
                    ) * 10

                    results[subject] = {
                        "Marks_Obtained": obtained,
                        "Maximum_Marks": maximum,
                        "Percentage": percentage,
                        "Normalized_Score": normalized_score
                    }

                # Store the latest results in session state
                st.session_state.assessment_results = results

                # # Save assessment results in the current demo session
                save_assessment(
                    profile["Student_ID"],
                    results
                )

                st.success(
                    "Assessment results saved successfully!"
                )

                st.success("Assessment submitted successfully!")

        # --------------------------------
        # RETRIEVE SAVED ASSESSMENT HISTORY
        # --------------------------------

        assessment_history = get_assessments(
            profile["Student_ID"]
        )

        # Generate personalized insights from saved assessment history
        insights = generate_student_insights(assessment_history)

        # --------------------------------
        # PERSONALIZED LEARNING INSIGHTS
        # --------------------------------

        st.divider()
        st.subheader("Your Personalized Learning Insights")


        if insights:

            st.write("### Your Learning Summary")

            st.metric(
                "Overall Average",
                f"{insights['Overall_Average']}%"
            )

            col1, col2 = st.columns(2)

            with col1:
                st.info(
                    f"Strongest Subject: "
                    f"{insights['Strongest_Subject']}"
                )

            with col2:
                st.warning(
                    f"Subject to Improve: "
                    f"{insights['Weakest_Subject']}"
                )

            st.write("### Your Personalized Recommendation")

            st.success(insights["Recommendation"])

            st.write(
                f"**Support Category:** "
                f"{insights['Support_Priority']}"
            )

        else:

            st.info(
                "Submit an assessment to receive personalized insights."
            )

                # --------------------------------
        # DISPLAY LATEST ASSESSMENT RESULTS
        # --------------------------------

        if st.session_state.assessment_results is not None:

            st.divider()
            st.subheader("📈 Your Latest Assessment Results")

            for subject, result in (
                st.session_state.assessment_results.items()
            ):

                st.write(f"### {subject}")

                st.write(
                    f"Marks: {result['Marks_Obtained']:g}/"
                    f"{result['Maximum_Marks']}"
                )

                st.write(
                    f"Percentage: {result['Percentage']:.1f}%"
                )

                st.write(
                    f"Standardized Score: "
                    f"{result['Normalized_Score']:.2f}/10"
                )

        # --------------------------------
        # MODERN STUDENT DASHBOARD
        # --------------------------------

        st.divider()

        # Welcome banner

        st.markdown(f"""
        <div style="
            background: linear-gradient(120deg, #5146B8, #8172E8);
            padding: 30px;
            border-radius: 18px;
            color: white;
            margin-bottom: 22px;
        ">
            <h2 style="color: white; margin-bottom: 8px;">
                Welcome back, {profile["Name"]}! 👋
            </h2>
            <p style="font-size: 16px; margin: 0;">
                Every step you take brings you closer to your learning goals.
            </p>
        </div>
        """, unsafe_allow_html=True)

        # Motivational quote

        st.markdown("""
        <div style="
            background-color: #EEEAFE;
            padding: 22px;
            border-left: 5px solid #8172E8;
            border-radius: 12px;
            margin-bottom: 25px;
        ">
            <p style="
                color: #5146B8;
                font-size: 18px;
                font-style: italic;
                margin-bottom: 8px;
            ">
                "Small steps every day lead to remarkable progress."
            </p>
            <p style="color: #555; margin: 0;">
                — EduGap
            </p>
        </div>
        """, unsafe_allow_html=True)

        # --------------------------------
        # PROFILE SUMMARY
        # --------------------------------
        st.subheader("📊 Your Learning Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                label="🎓 Your Class",
                value=profile["Class"]
            )

        with col2:
            st.metric(
                label="📚 Subjects",
                value=len(profile["Subjects"])
            )

        with col3:
            st.metric(
                label="📝 Saved Subject Results",
                value=len(assessment_history)
            )

        # --------------------------------
        # SUBJECT CARDS
        # --------------------------------

        st.subheader("📖 Your Subjects")

        subject_columns = st.columns(
            min(len(profile["Subjects"]), 3)
        )

        for i, subject in enumerate(profile["Subjects"]):

            with subject_columns[i % len(subject_columns)]:

                st.markdown(f"""
                <div style="
                    background: white;
                    padding: 20px;
                    border-radius: 14px;
                    border: 1px solid #E5E7F2;
                    margin-bottom: 12px;
                ">
                    <h4 style="color: #5146B8; margin: 0;">
                        📘 {subject}
                    </h4>
                    <p style="color: #777; margin-top: 8px;">
                        Track your learning progress
                    </p>
                </div>
                """, unsafe_allow_html=True)

        # --------------------------------
        # SUBJECT-WISE PERFORMANCE
        # --------------------------------

        st.divider()
        st.subheader("📈 Your Learning Performance")

        # Use current results if available.
        # Otherwise, use the most recently saved result for each subject.

        latest_results = {}

        if st.session_state.assessment_results:

            latest_results = st.session_state.assessment_results

        else:

            for record in assessment_history:

                subject = record[2]

                if subject not in latest_results:

                    latest_results[subject] = {
                        "Marks_Obtained": record[3],
                        "Maximum_Marks": record[4],
                        "Percentage": record[5],
                        "Normalized_Score": record[6]
                    }

        if latest_results:

            for subject, values in latest_results.items():

                percentage = values["Percentage"]

                st.write(
                    f"**{subject}** — {percentage:.1f}%"
                )

                st.progress(percentage / 100)

        else:

            st.info(
                "Complete your first assessment to see "
                "your subject-wise performance here."
            )

        # --------------------------------
        # ASSESSMENT HISTORY
        # --------------------------------

        st.divider()
        st.subheader("🗂️ Assessment History")

        if assessment_history:

            history_data = []

            for record in assessment_history:

                history_data.append({
                    "Subject": record[2],
                    "Marks Obtained": record[3],
                    "Maximum Marks": record[4],
                    "Percentage": round(record[5], 2),
                    "Date": record[7]
                })

            st.dataframe(
                history_data,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "No previous assessments found. "
                "Submit your first assessment to begin tracking progress."
            )



        # --------------------------------
        # PERFORMANCE ANALYTICS
        # --------------------------------

        st.divider()
        st.subheader("📊 Your Performance Analytics")

        if assessment_history:

            # Sort records by assessment ID so older attempts
            # come before newer attempts.
            chronological_history = sorted(
                assessment_history,
                key=lambda record: record[0]
            )

            subject_scores = {}

            for record in chronological_history:

                subject = record[2]
                percentage = record[5]

                if subject not in subject_scores:
                    subject_scores[subject] = []

                subject_scores[subject].append(percentage)

            # Calculate each subject's average percentage.
            average_scores = {}

            for subject, scores in subject_scores.items():

                average = sum(scores) / len(scores)

                average_scores[subject] = round(average, 2)

            # Identify strongest and weakest subjects.
            strongest_subject = max(
                average_scores,
                key=average_scores.get
            )

            weakest_subject = min(
                average_scores,
                key=average_scores.get
            )

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Strongest Subject",
                    strongest_subject,
                    f"{average_scores[strongest_subject]}%"
                )

            with col2:
                st.metric(
                    "Needs More Attention",
                    weakest_subject,
                    f"{average_scores[weakest_subject]}%"
                )

            st.write("### Average Subject Performance")

            chart_data = {
                "Subject": list(average_scores.keys()),
                "Average Percentage": list(average_scores.values())
            }

            st.bar_chart(
                chart_data,
                x="Subject",
                y="Average Percentage"
            )

            # --------------------------------
            # STUDENT PROGRESS TRACKING
            # --------------------------------

            st.divider()
            st.subheader("📈 Your Learning Progress")

            for subject, scores in subject_scores.items():

                if len(scores) >= 2:

                    previous_score = scores[-2]
                    latest_score = scores[-1]

                    improvement = round(
                        latest_score - previous_score, 2
                    )

                    if improvement > 0:

                        st.success(
                            f"{subject}: Improved by "
                            f"{improvement} percentage points."
                        )

                    elif improvement < 0:

                        st.warning(
                            f"{subject}: Decreased by "
                            f"{abs(improvement)} percentage points."
                        )

                    else:

                        st.info(
                            f"{subject}: Performance remained the same."
                        )

                else:

                    st.info(
                        f"{subject}: Submit another assessment "
                        "to track progress."
                    )

        else:

            st.info(
                "Submit an assessment to generate performance "
                "analytics and track your progress."
            )


# --------------------------------
# 8. ABOUT PAGE
# --------------------------------

elif page == "About EduGap":

    st.title("💡 About EduGap")

    st.write(
        "EduGap is a student-focused learning analysis platform "
        "designed to help students identify learning gaps "
        "and improve through personalized insights."
    )

    st.subheader("Our Mission")

    st.write(
        "To make learning more personalized, understandable, "
        "and accessible to students."
    )

    st.success(
        "Every student deserves the opportunity to improve!"
    )
