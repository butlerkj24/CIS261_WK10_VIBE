"""Student Grade Calculator

Option A is used: a list of dictionaries where each record stores the student's
name, ID, test scores, calculated average, and letter grade.
"""

from pathlib import Path

DATA_FILE = "student_grades.txt"


def calculate_student_record(student):
    """Return a student record with average and grade added."""
    try:
        test1 = float(student['test1'])
        test2 = float(student['test2'])
        test3 = float(student['test3'])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("Test scores must be numeric values.") from exc

    average = round((test1 + test2 + test3) / 3, 2)
    grade = determine_grade(average)

    record = {
        'name': str(student.get('name', '')).strip(),
        'id': str(student.get('id', '')).strip(),
        'test1': round(test1, 2),
        'test2': round(test2, 2),
        'test3': round(test3, 2),
        'average': average,
        'grade': grade,
    }
    return record


def determine_grade(average):
    """Return the letter grade for a numeric average."""
    if average >= 90:
        return 'A'
    if average >= 80:
        return 'B'
    if average >= 70:
        return 'C'
    if average >= 60:
        return 'D'
    return 'F'


def load_students(file_path=DATA_FILE):
    """Load student records from the pipe-delimited file."""
    path = Path(file_path)
    if not path.exists():
        print("No existing student records found. Starting with an empty list.")
        return []

    students = []
    try:
        with path.open('r', encoding='utf-8') as handle:
            for line_number, raw_line in enumerate(handle, start=1):
                line = raw_line.strip()
                if not line:
                    continue

                parts = line.split('|')
                if len(parts) != 7:
                    print(f"Skipping invalid record at line {line_number}.")
                    continue

                name, student_id, test1, test2, test3, average, grade = parts
                student = {
                    'name': name,
                    'id': student_id,
                    'test1': float(test1),
                    'test2': float(test2),
                    'test3': float(test3),
                    'average': float(average),
                    'grade': grade,
                }
                students.append(student)
    except OSError as exc:
        print(f"Error loading student records: {exc}")
        return []

    return students


def save_students(students, file_path=DATA_FILE):
    """Save student records to the pipe-delimited file."""
    path = Path(file_path)
    try:
        with path.open('w', encoding='utf-8') as handle:
            for student in students:
                handle.write(
                    f"{student['name']}|{student['id']}|{student['test1']:.2f}|"
                    f"{student['test2']:.2f}|{student['test3']:.2f}|"
                    f"{student['average']:.2f}|{student['grade']}\n"
                )
        print(f"Student records saved to {path.name}.")
        return True
    except OSError as exc:
        print(f"Error saving student records: {exc}")
        return False


def search_student(students, name):
    """Search for a student by name (case-insensitive)."""
    target = name.strip().lower()
    for student in students:
        if student['name'].lower() == target:
            return student
    return None


def display_students(students):
    """Display all students in a formatted table."""
    if not students:
        print("\nNo student records to display.")
        return

    print("\nStudent Grade Records")
    print("-" * 100)
    print(f"{'Name':<15} {'ID':<10} {'Test 1':>8} {'Test 2':>8} {'Test 3':>8} {'Average':>9} {'Grade':>6}")
    print("-" * 100)

    for student in students:
        print(
            f"{student['name']:<15} {student['id']:<10} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>9.2f} {student['grade']:>6}"
        )
    print("-" * 100)


def display_class_statistics(students):
    """Display highest average, lowest average, and class average."""
    if not students:
        print("\nNo student records available for statistics.")
        return

    averages = [student['average'] for student in students]
    highest = max(averages)
    lowest = min(averages)
    class_average = round(sum(averages) / len(averages), 2)

    print("\nClass Statistics")
    print("-" * 40)
    print(f"Highest Average: {highest:.2f}")
    print(f"Lowest Average:  {lowest:.2f}")
    print(f"Class Average:   {class_average:.2f}")
    print("-" * 40)


def add_student_record(students):
    """Prompt the user for a new student record and add it to the list."""
    print("\nAdd a New Student")
    name = input("Enter student name: ").strip()
    if not name:
        print("Student name cannot be blank.")
        return

    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be blank.")
        return

    while True:
        try:
            test1 = float(input("Enter Test 1 score: "))
            test2 = float(input("Enter Test 2 score: "))
            test3 = float(input("Enter Test 3 score: "))
            break
        except ValueError:
            print("Please enter numeric scores only.")

    record = calculate_student_record({
        'name': name,
        'id': student_id,
        'test1': test1,
        'test2': test2,
        'test3': test3,
    })
    students.append(record)
    save_students(students)
    print(f"Added {record['name']} successfully.")


def run_menu(students):
    """Run the interactive menu for the grade calculator."""
    while True:
        print("\nStudent Grade Calculator")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search student by name")
        print("4. Show class statistics")
        print("5. Save records")
        print("ESC. Exit")

        choice = input("Choose an option: ").strip().upper()
        if choice in ('ESC', '\\x1B') or choice == chr(27):
            print("Exiting Student Grade Calculator. Goodbye!")
            break

        if choice == '1':
            add_student_record(students)
        elif choice == '2':
            display_students(students)
        elif choice == '3':
            target = input("Enter student name to search: ").strip()
            result = search_student(students, target)
            if result:
                print("\nStudent found:")
                print(f"Name: {result['name']} | ID: {result['id']} | Average: {result['average']:.2f} | Grade: {result['grade']}")
            else:
                print("No student found with that name.")
        elif choice == '4':
            display_class_statistics(students)
        elif choice == '5':
            save_students(students)
        else:
            print("Invalid option. Please choose 1-5 or press ESC to exit.")


def main():
    """Load records, start the program, and save on exit."""
    print("Using Option A: a list of dictionaries for student records.")
    students = load_students()
    run_menu(students)
    save_students(students)


if __name__ == "__main__":
    main()
