import unittest
from grade_calculator import StudentGradeCalculator, assign_grade


class TestStudentGradeCalculator(unittest.TestCase):
    def setUp(self) -> None:
        self.calc = StudentGradeCalculator(pass_percentage=40.0)

    def test_grade_boundaries(self) -> None:
        self.assertEqual(assign_grade(95), "A+")
        self.assertEqual(assign_grade(82), "A")
        self.assertEqual(assign_grade(74), "B")
        self.assertEqual(assign_grade(61), "C")
        self.assertEqual(assign_grade(50), "D")
        self.assertEqual(assign_grade(35), "F")

    def test_passing_student_report(self) -> None:
        report = self.calc.evaluate(
            "Aarav Sharma",
            {
                "Math": 92,
                "Physics": 88,
                "Chemistry": 85,
                "English": 90,
            },
        )
        self.assertEqual(report.total_obtained, 355)
        self.assertEqual(report.total_max, 400)
        self.assertAlmostEqual(report.overall_percentage, 88.75)
        self.assertEqual(report.overall_grade, "A")
        self.assertTrue(report.passed)

    def test_subject_failure_overrides_overall_grade(self) -> None:
        report = self.calc.evaluate(
            "Priya Verma",
            {
                "Math": 95,
                "Science": 92,
                "History": 28,
            },
        )
        self.assertFalse(report.passed)
        self.assertEqual(report.overall_grade, "F")

    def test_invalid_marks_raise_error(self) -> None:
        with self.assertRaises(ValueError):
            self.calc.evaluate("Student", {"Math": 105})
        with self.assertRaises(ValueError):
            self.calc.evaluate("", {"Math": 80})


if __name__ == "__main__":
    unittest.main()
