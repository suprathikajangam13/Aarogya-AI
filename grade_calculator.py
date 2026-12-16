from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class SubjectResult:
    subject: str
    marks_obtained: float
    max_marks: float
    percentage: float
    grade: str
    passed: bool


@dataclass(frozen=True)
class StudentReport:
    student_name: str
    subjects: list[SubjectResult]
    total_obtained: float
    total_max: float
    overall_percentage: float
    overall_grade: str
    passed: bool
    remarks: str


def assign_grade(percentage: float) -> str:
    """Map a percentage score (0-100) to a letter grade."""
    if percentage >= 90:
        return "A+"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 50:
        return "D"
    return "F"


def get_remarks(grade: str, passed: bool) -> str:
    if not passed:
        return "Fail — One or more subjects did not meet the passing threshold."
    remarks_map = {
        "A+": "Outstanding performance!",
        "A": "Excellent work!",
        "B": "Good performance, keep it up.",
        "C": "Satisfactory, room for improvement.",
        "D": "Passed, needs additional focus.",
    }
    return remarks_map.get(grade, "Passed.")


class StudentGradeCalculator:
    """Calculates subject percentages, overall percentage, grades, and pass/fail results."""

    def __init__(self, pass_percentage: float = 40.0) -> None:
        if not 0 <= pass_percentage <= 100:
            raise ValueError("pass_percentage must be between 0 and 100.")
        self.pass_percentage = float(pass_percentage)

    def evaluate(
        self,
        student_name: str,
        subject_marks: Mapping[str, tuple[float, float] | float],
        default_max_marks: float = 100.0,
    ) -> StudentReport:
        if not student_name or not student_name.strip():
            raise ValueError("Student name cannot be empty.")
        if not subject_marks:
            raise ValueError("At least one subject is required.")
        if default_max_marks <= 0:
            raise ValueError("default_max_marks must be greater than zero.")

        subject_results: list[SubjectResult] = []
        total_obtained = 0.0
        total_max = 0.0

        for subject, entry in subject_marks.items():
            clean_subject = subject.strip()
            if not clean_subject:
                raise ValueError("Subject name cannot be empty.")

            if isinstance(entry, tuple):
                obtained, max_m = float(entry[0]), float(entry[1])
            else:
                obtained, max_m = float(entry), float(default_max_marks)

            if max_m <= 0:
                raise ValueError(f"Maximum marks for '{clean_subject}' must be positive.")
            if not 0 <= obtained <= max_m:
                raise ValueError(
                    f"Marks for '{clean_subject}' ({obtained}) must be between 0 and {max_m}."
                )

            pct = round((obtained / max_m) * 100, 2)
            subj_grade = assign_grade(pct)
            subj_passed = pct >= self.pass_percentage

            subject_results.append(
                SubjectResult(
                    subject=clean_subject,
                    marks_obtained=round(obtained, 2),
                    max_marks=round(max_m, 2),
                    percentage=pct,
                    grade=subj_grade,
                    passed=subj_passed,
                )
            )
            total_obtained += obtained
            total_max += max_m

        overall_pct = round((total_obtained / total_max) * 100, 2)
        overall_grade = assign_grade(overall_pct)
        all_subjects_passed = all(item.passed for item in subject_results)
        overall_passed = all_subjects_passed and (overall_pct >= self.pass_percentage)
        if not overall_passed:
            overall_grade = "F"

        return StudentReport(
            student_name=student_name.strip(),
            subjects=subject_results,
            total_obtained=round(total_obtained, 2),
            total_max=round(total_max, 2),
            overall_percentage=overall_pct,
            overall_grade=overall_grade,
            passed=overall_passed,
            remarks=get_remarks(overall_grade, overall_passed),
        )


def format_report_card(report: StudentReport) -> str:
    """Render a clean formatted report card table for CLI display."""
    line = "=" * 64
    sub_line = "-" * 64
    rows = [
        line,
        f"STUDENT REPORT CARD — {report.student_name.upper()}",
        line,
        f"{'Subject':<22}{'Marks':>14}{'Percentage':>14}{'Grade':>7}{'Status':>7}",
        sub_line,
    ]
    for item in report.subjects:
        marks_str = f"{item.marks_obtained:g}/{item.max_marks:g}"
        status = "PASS" if item.passed else "FAIL"
        rows.append(
            f"{item.subject:<22}{marks_str:>14}{item.percentage:>13.2f}%{item.grade:>7}{status:>7}"
        )

    final_status = "PASS" if report.passed else "FAIL"
    total_str = f"{report.total_obtained:g}/{report.total_max:g}"
    rows.extend(
        [
            sub_line,
            f"{'TOTAL / OVERALL':<22}{total_str:>14}{report.overall_percentage:>13.2f}%{report.overall_grade:>7}{final_status:>7}",
            line,
            f"Remarks: {report.remarks}",
            line,
        ]
    )
    return "\n".join(rows)
