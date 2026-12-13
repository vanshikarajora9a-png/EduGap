# --------------------------------
# EDUGAP STUDENT ANALYSIS ENGINE
# --------------------------------

def generate_student_insights(assessment_history):

    if not assessment_history:
        return None

    # Store scores subject-wise
    subject_scores = {}

    for record in assessment_history:

        subject = record[2]
        percentage = record[5]

        if subject not in subject_scores:
            subject_scores[subject] = []

        subject_scores[subject].append(percentage)

    # Calculate subject averages
    average_scores = {}

    for subject, scores in subject_scores.items():

        average_scores[subject] = round(
            sum(scores) / len(scores), 2
        )

    # Identify strongest and weakest subjects
    strongest_subject = max(
        average_scores,
        key=average_scores.get
    )

    weakest_subject = min(
        average_scores,
        key=average_scores.get
    )

    # Generate a basic subject recommendation
    recommendations = {
        "Physics": "Practise numerical problems and review formulas.",
        "Chemistry": "Revise chemical concepts and reactions.",
        "Mathematics": "Practise topic-wise mathematical questions.",
        "Maths": "Practise topic-wise mathematical questions.",
        "Biology": "Review diagrams and important biological concepts."
    }

    recommendation = recommendations.get(
        weakest_subject,
        "Review the topics in which you need more practice."
    )

    # Calculate overall average
    overall_average = round(
        sum(average_scores.values()) / len(average_scores),
        2
    )

    # Classify support priority
    if overall_average < 50:
        support_priority = "High Priority"

    elif overall_average < 70:
        support_priority = "Moderate Priority"

    else:
        support_priority = "Regular Support"

    # Create final insights
    insights = {
        "Strongest_Subject": strongest_subject,
        "Weakest_Subject": weakest_subject,
        "Average_Scores": average_scores,
        "Overall_Average": overall_average,
        "Recommendation": recommendation,
        "Support_Priority": support_priority
    }

    return insights