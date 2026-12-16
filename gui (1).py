import tkinter as tk
from tkinter import messagebox, ttk
from grade_calculator import StudentGradeCalculator


class GradeCalculatorGUI:
    """Desktop GUI for entering subject marks and displaying student grades."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Student Grade Calculator")
        self.root.geometry("620x520")
        self.root.resizable(False, False)
        self.calculator = StudentGradeCalculator(pass_percentage=40.0)
        self.entries: list[tuple[tk.Entry, tk.Entry, tk.Entry]] = []

        header = tk.Frame(root, padx=14, pady=10)
        header.pack(fill="x")

        tk.Label(header, text="Student Name:", font=("Segoe UI", 10, "bold")).grid(row=0, column=0, sticky="w")
        self.name_entry = tk.Entry(header, font=("Segoe UI", 10), width=32)
        self.name_entry.grid(row=0, column=1, padx=8)

        tk.Button(header, text="+ Add Subject", command=self.add_subject_row).grid(row=0, column=2, padx=4)
        tk.Button(header, text="Calculate Result", command=self.calculate, bg="#2563eb", fg="white").grid(
            row=0, column=3, padx=4
        )

        table_header = tk.Frame(root, padx=14)
        table_header.pack(fill="x")
        tk.Label(table_header, text="Subject Name", width=26, anchor="w", font=("Segoe UI", 9, "bold")).grid(row=0, column=0)
        tk.Label(table_header, text="Marks Obtained", width=16, anchor="w", font=("Segoe UI", 9, "bold")).grid(row=0, column=1)
        tk.Label(table_header, text="Max Marks", width=14, anchor="w", font=("Segoe UI", 9, "bold")).grid(row=0, column=2)

        self.rows_frame = tk.Frame(root, padx=14, pady=4)
        self.rows_frame.pack(fill="x")

        for default_subj in ["Mathematics", "Science", "English", "History", "Computer Science"]:
            self.add_subject_row(default_subj)

        columns = ("subject", "marks", "percentage", "grade", "status")
        self.tree = ttk.Treeview(root, columns=columns, show="headings", height=7)
        for col, title, width in [
            ("subject", "Subject", 180),
            ("marks", "Marks", 110),
            ("percentage", "Percentage", 100),
            ("grade", "Grade", 80),
            ("status", "Result", 90),
        ]:
            self.tree.heading(col, text=title)
            self.tree.column(col, width=width, anchor="center" if col != "subject" else "w")
        self.tree.pack(fill="x", padx=14, pady=8)

        self.summary_var = tk.StringVar(value="Enter subject marks and click 'Calculate Result'.")
        tk.Label(
            root,
            textvariable=self.summary_var,
            font=("Segoe UI", 10, "bold"),
            fg="#1e293b",
            padx=14,
            pady=6,
        ).pack(fill="x")

    def add_subject_row(self, subject_name: str = "") -> None:
        if len(self.entries) >= 8:
            messagebox.showinfo("Limit Reached", "Maximum 8 subjects supported in the form.")
            return
        row_idx = len(self.entries)
        subj_entry = tk.Entry(self.rows_frame, width=28)
        subj_entry.insert(0, subject_name)
        subj_entry.grid(row=row_idx, column=0, pady=2, padx=(0, 8))

        marks_entry = tk.Entry(self.rows_frame, width=16)
        marks_entry.grid(row=row_idx, column=1, pady=2, padx=(0, 8))

        max_entry = tk.Entry(self.rows_frame, width=14)
        max_entry.insert(0, "100")
        max_entry.grid(row=row_idx, column=2, pady=2)

        self.entries.append((subj_entry, marks_entry, max_entry))

    def calculate(self) -> None:
        student_name = self.name_entry.get().strip()
        subject_marks: dict[str, tuple[float, float]] = {}

        try:
            for subj_e, marks_e, max_e in self.entries:
                subj = subj_e.get().strip()
                raw_marks = marks_e.get().strip()
                raw_max = max_e.get().strip()
                if not subj and not raw_marks:
                    continue
                if not subj or not raw_marks or not raw_max:
                    raise ValueError("Complete all fields for each entered subject.")
                subject_marks[subj] = (float(raw_marks), float(raw_max))

            report = self.calculator.evaluate(student_name, subject_marks)
        except ValueError as err:
            messagebox.showerror("Input Error", str(err))
            return

        for row in self.tree.get_children():
            self.tree.delete(row)

        for item in report.subjects:
            self.tree.insert(
                "",
                "end",
                values=(
                    item.subject,
                    f"{item.marks_obtained:g}/{item.max_marks:g}",
                    f"{item.percentage:.2f}%",
                    item.grade,
                    "PASS" if item.passed else "FAIL",
                ),
            )

        status_text = "PASS" if report.passed else "FAIL"
        self.summary_var.set(
            f"Total: {report.total_obtained:g}/{report.total_max:g}  |  "
            f"Percentage: {report.overall_percentage:.2f}%  |  "
            f"Grade: {report.overall_grade} ({status_text}) — {report.remarks}"
        )


if __name__ == "__main__":
    window = tk.Tk()
    GradeCalculatorGUI(window)
    window.mainloop()
