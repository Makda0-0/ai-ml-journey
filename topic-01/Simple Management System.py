class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def show(self):
        print(f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}")


students = []  # list of Student objects


def add_student():
    name = input("Name: ")
    age = input("Age: ")
    grade = input("Grade: ")
    students.append(Student(name, age, grade))
    print("Student added.")


def view_students():
    if not students:
        print("No students yet.")
        return
    for i, s in enumerate(students):
        print(f"{i}. ", end="")
        s.show()


def update_student():
    view_students()
    idx = int(input("Which student number to update? "))
    if 0 <= idx < len(students):
        students[idx].name = input("New name: ")
        students[idx].age = input("New age: ")
        students[idx].grade = input("New grade: ")
        print("Updated.")
    else:
        print("Invalid number.")


def delete_student():
    view_students()
    idx = int(input("Which student number to delete? "))
    if 0 <= idx < len(students):
        students.pop(idx)
        print("Deleted.")
    else:
        print("Invalid number.")


def menu():
    while True:
        print("\n1. Add  2. View  3. Update  4. Delete  5. Quit")
        choice = input("Pick 1-5: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


menu()