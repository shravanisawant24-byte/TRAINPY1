'''class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print("-" * 20)


class StudentManagementSystem:
    def __init__(self):
        self.studentsList = []

    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.studentsList.append(student)
        return True

    def display_students(self):
        if not self.studentsList:
            print("No student records found.")
            return

        for student in self.studentsList:
            student.display()

    def find_student(self, roll_no):
        for student in self.studentsList:
            if student.roll_no == roll_no:
                student.display()
                return
        print("Student with roll number", roll_no, "not found.")


def main():
    
    sms = StudentManagementSystem()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Find Student by Roll Number")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

 
        if choice == "1":
            name = input("Enter student name: ")
            roll_no = input("Enter roll number: ")
            marks = float(input("Enter marks: "))
            sms.add_student(name, roll_no, marks)
            print("Student added successfully!")

        elif choice == "2":
            print("\n--- Student Records ---")
            sms.display_students()

        elif choice == "3":
            roll_no = input("Enter roll number to search: ")
            sms.find_student(roll_no)

        elif choice == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()



class Employee:
     def __init__(self, name, id, dept,salary):
        self.name = name
        self.id = id
        self.dept = dept
        self.salary = salary

     def display(self):
        print("Name:", self.name)
        print("Id:", self.id)
        print("Department:", self.dept)
        print("Salary:", self.salary)
        print("-" * 20)


class EmployeeManagementSystem:
    def __init__(self):
        self.EmployeesList = []

    def add_employee(self, name, id, dept,salary):
        employee = Employee(name, id, dept,salary)
        self.EmployeesList.append(employee)
        return True

    def display_employees(self):
        if not self.EmployeesList:
            print("No employee records found.")
            return

        for employee in self.EmployeesList:
            employee.display()

    def find_employee(self, id):
        for employee in self.EmployeesList:
            if employee.id == id:
                employee.display()
                return
        print("Employee with Id", id, "not found.")


def main():
    
    ems = EmployeeManagementSystem()

    while True:
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. Display All Employees")
        print("3. Find Employees by Id")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

 
        if choice == "1":
            name = input("Enter employee name: ")
            id = input("Enter id: ")
            dept =input("Enter department: ")
            salary =int(input("Enter salary: "))
            ems.add_employee(name, id, dept, salary)
            print("Employee added successfully!")

        elif choice == "2":
            print("\n--- Employee Records ---")
            ems.display_employees()

        elif choice == "3":
            id = input("Enter employee id to search: ")
            ems.find_employee(id)

        elif choice == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
'''
#using try and except
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print("-" * 20)


class StudentManagementSystem:
    def __init__(self):
        self.studentsList = []

    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.studentsList.append(student)
        return True

    def display_students(self):
        if not self.studentsList:
            print("No student records found.")
            return

        for student in self.studentsList:
            student.display()

    def find_student(self, roll_no):
        for student in self.studentsList:
            if student.roll_no == roll_no:
                student.display()
                return
        print("Student with roll number", roll_no, "not found.")


def main():
    
    sms = StudentManagementSystem()

    while True:
        try:
            print("\n--- Student Management System ---")
            print("1. Add Student")
            print("2. Display All Students")
            print("3. Find Student by Roll Number")
            print("4. Exit")

            choice = input("Enter your choice (1-4): ")

 
            if choice == "1":
             name = input("Enter student name: ")
             roll_no = input("Enter roll number: ")
             marks = float(input("Enter marks: "))
             print("Student added successfully!")

            elif choice == "2":
             print("\n--- Student Records ---")
             sms.display_students()

            elif choice == "3":
             roll_no = input("Enter roll number to search: ")
             sms.find_student(roll_no)

            elif choice == "4":
             print("Exiting program. Goodbye!")
             break

            else:
             print("Invalid choice. Please enter 1, 2, 3, or 4.")
        except ValueError:
           print("ERROR! Please enter valid numeric value")

        except NameError:
           print("ERROR! Variable is not defined! ")        


if __name__ == "__main__":
    main()

    