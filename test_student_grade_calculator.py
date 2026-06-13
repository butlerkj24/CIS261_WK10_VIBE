import os
import tempfile
import unittest

import VIBE


class StudentGradeCalculatorTests(unittest.TestCase):
    def test_calculate_average_and_grade(self):
        student = {
            'name': 'Ava',
            'id': 'S1',
            'test1': 90,
            'test2': 85,
            'test3': 88,
        }

        result = VIBE.calculate_student_record(student)

        self.assertEqual(result['average'], 87.67)
        self.assertEqual(result['grade'], 'B')

    def test_save_and_load_records(self):
        students = [
            {'name': 'Ava', 'id': 'S1', 'test1': 90, 'test2': 85, 'test3': 88, 'average': 87.67, 'grade': 'B'}
        ]

        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = os.path.join(temp_dir, 'student_grades.txt')
            VIBE.save_students(students, file_path)
            loaded = VIBE.load_students(file_path)

        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0]['name'], 'Ava')
        self.assertEqual(loaded[0]['grade'], 'B')

    def test_find_student_case_insensitive(self):
        students = [
            {'name': 'Ava', 'id': 'S1', 'test1': 90, 'test2': 85, 'test3': 88, 'average': 87.67, 'grade': 'B'}
        ]

        result = VIBE.search_student(students, 'ava')

        self.assertEqual(result['id'], 'S1')


if __name__ == '__main__':
    unittest.main()
