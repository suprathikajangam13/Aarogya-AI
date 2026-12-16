from grade_calculator import StudentGradeCalculator, format_report_card


def prompt_float(prompt: str) -> float:
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Invalid number. Please enter a valid numeric value.")


def prompt_int(prompt: str, min_val: int = 1) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            val = int(raw)
            if val < min_val:
                print(f"Please enter an integer >= {min_val}.")
                continue
            return val
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def run_cli() -> None:
    print("=== Student Grade Calculator ===")
    student_name = input("Enter student name: ").strip()
    while not student_name:
        student_name = input("Student name cannot be empty. Enter student name: ").strip()

    num_subjects = prompt_int("Enter number of subjects: ", min_val=1)
    subject_marks: dict[str, tuple[float, float]] = {}

    for idx in range(1, num_subjects + 1):
        subject = input(f"\nSubject {idx} name: ").strip()
        while not subject or subject in subject_marks:
            subject = input(f"Enter a unique, non-empty name for Subject {idx}: ").strip()

        max_marks = prompt_float(f"Maximum marks for {subject} (default 100): ")
        while max_marks <= 0:
            max_marks = prompt_float("Maximum marks must be > 0. Re-enter: ")

        obtained = prompt_float(f"Marks obtained in {subject} (0 - {max_marks:g}): ")
        while not 0 <= obtained <= max_marks:
            obtained = prompt_float(f"Marks must be between 0 and {max_marks:g}. Re-enter: ")

        subject_marks[subject] = (obtained, max_marks)

    calculator = StudentGradeCalculator(pass_percentage=40.0)
    report = calculator.evaluate(student_name=student_name, subject_marks=subject_marks)
    print("\n" + format_report_card(report))


if __name__ == "__main__":
    run_cli()
