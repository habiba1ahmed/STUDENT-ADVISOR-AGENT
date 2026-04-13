def student_advisor_agent():

    try:
        gpa = float(input("Enter your current GPA (0.0 - 4.0): "))
        attendance = float(input("Enter your attendance percentage (0 - 100): "))
    except ValueError:
        print("Please enter valid numbers only.")
        return

    if gpa < 0 or gpa > 4.0 or attendance < 0 or attendance > 100:
        print("Invalid input! GPA must be 0-4.0 and attendance 0-100.")
        return

    if gpa < 2.0 or attendance < 50:
        status = "CRITICAL SITUATION"
        action = "You are at risk of probation/failure. Meet your advisor THIS WEEK."

    elif attendance < 70:
        status = "Low Attendance Alert"
        action = "Improve attendance urgently to avoid academic probation."

    elif gpa < 2.7 and attendance >= 70:
        status = "GPA Improvement Needed"
        action = "Seek tutoring and academic support immediately."

    elif 2.7 <= gpa < 3.3 and attendance >= 70:
        status = "Satisfactory — Can Improve"
        action = "Focus on raising your GPA. Consider extra credit opportunities."

    elif gpa >= 3.3 and attendance >= 85:
        status = "Strong Academic Standing"
        action = "Keep your current pace. You are doing very well."

    elif gpa >= 3.7 and attendance >= 95:
        status = "Outstanding Performance"
        action = "You qualify for Dean's List / Scholarships. Apply now!"

    else:
        status = "Good Standing"
        action = "You are on track. Set clear goals to keep improving."

    print("\n" + "-" * 50)
    print(f"  GPA         : {gpa:.2f}")
    print(f"  Attendance  : {attendance:.1f}%")
    print(f"  STATUS      : {status}")
    print(f"  ACTION      : {action}")
    print("-" * 50)


if __name__ == "__main__":
    student_advisor_agent()