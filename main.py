from student import Student

students = []


def add_student():
    roll_no = int(input("Enter Roll Number: "))

    for student in students:
        if student.roll_no == roll_no:
            print("Roll Number already exists!")
            return

    name = input("Enter Name: ")
    marks = float(input("Enter Marks: "))

    if not Student.validate_marks(marks):
        print("Marks must be between 0 and 100")
        return

    students.append(Student(roll_no, name, marks))
    print("Student Added Successfully")


def view_students():
    if not students:
        print("No students found")
        return

    for student in students:
        student.display()


def search_student():
    roll_no = int(input("Enter Roll Number: "))

    for student in students:
        if student.roll_no == roll_no:
            student.display()
            return

    print("Student Not Found")


def update_marks():
    roll_no = int(input("Enter Roll Number: "))

    for student in students:
        if student.roll_no == roll_no:
            marks = float(input("Enter New Marks: "))

            if not Student.validate_marks(marks):
                print("Marks must be between 0 and 100")
                return

            student.marks = marks
            print("Marks Updated Successfully")
            return

    print("Student Not Found")


def delete_student():
    roll_no = int(input("Enter Roll Number: "))

    for student in students:
        if student.roll_no == roll_no:
            students.remove(student)
            print("Student Deleted Successfully")
            return

    print("Student Not Found")


def show_topper():
    if not students:
        print("No students found")
        return

    topper = students[0]

    for student in students:
        if student.marks > topper.marks:
            topper = student

    print("\nTopper Details")
    topper.display()


def menu():
    while True:
        print("\n==============================")
        print(" Student Management System")
        print("==============================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Show Topper")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_marks()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            show_topper()
        elif choice == "7":
            print("Exiting...")
            break
        else:
            print("Invalid Choice")


if __name__ == "__main__":
    menu()