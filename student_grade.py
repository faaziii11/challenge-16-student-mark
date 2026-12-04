"""
Student Marks Calculator

Calculates the total marks, average marks and grade of a student
based on marks obtained in Mathematics, Python and Chemistry.

Grading scheme (based on average):
    80 or above      -> Grade A
    60 to below 80   -> Grade B
    below 60         -> Grade C
"""

SUBJECTS = ["Mathematics", "Python", "Chemistry"]


def get_marks(subject):
    """Prompt until the user enters a valid mark between 0 and 100."""
    while True:
        try:
            marks = float(input(f"Enter marks for {subject}: "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def calculate_total(marks_list):
    return sum(marks_list)


def calculate_average(total, count):
    return total / count


def assign_grade(average):
    if average >= 80:
        return "A"
    elif average >= 60:
        return "B"
    else:
        return "C"


def main():
    marks_list = [get_marks(subject) for subject in SUBJECTS]

    total = calculate_total(marks_list)
    average = calculate_average(total, len(SUBJECTS))
    grade = assign_grade(average)

    print("\n----- Result -----")
    print(f"Total Marks   : {total:.2f} / {len(SUBJECTS) * 100}")
    print(f"Average Marks : {average:.2f}")
    print(f"Grade         : {grade}")


if __name__ == "__main__":
    main()
