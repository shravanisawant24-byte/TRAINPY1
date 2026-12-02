class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Student Name:", self.name)
        print("Rollno:", self.roll_no)
        print("Marks:", self.marks)


class StudentManagementSystem:
    def __init__(self):
        self.studentList = []

    def add_students(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.studentList.append(student)
        return True

    def display_students(self):
        if not self.studentList:
            print("No student record found")
            return

        for student in self.studentList:
            student.display()
    def find_student(self,name):
        for student in self.studentList:
            if student.name == name:
                return student
        return None            


def main():
    system = StudentManagementSystem()
    system.add_students(1, 22 , 34)
    system.add_students(2, 13, 35)
    print("All Students:")
    system.display_students()

    print("\Finding Student 1:")
    student = system.find_student(1)
    if student:
        student.display()
    else:
        print("Student Not Found ")    

   # display menu add student find stud delete student 
   
    
    

if __name__ == "__main__":
    main()