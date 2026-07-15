from student import Student

students = []


def find_student(roll_no):
    for student in students:
        if student.roll_no == roll_no:
            return student
    return None


def add_student():
    roll = int(input("Enter Roll Number : "))

    if find_student(roll):
        print("Roll Number already exists.")
        return

    name = input("Enter Name : ")
    marks = int(input("Enter Marks : "))

    if not Student.valid_marks(marks):
        print("Invalid Marks")
        return

    students.append(Student(roll, name, marks))
    print("Student Added Successfully")


def view_students():
    if len(students) == 0:
        print("No Student Records Found")
        return

    for student in students:
        student.display()


def search_student():
    roll = int(input("Enter Roll Number : "))

    student = find_student(roll)

    if student:
        student.display()
    else:
        print("Student Not Found")


def update_marks():
    roll = int(input("Enter Roll Number : "))

    student = find_student(roll)

    if student:
        marks = int(input("Enter New Marks : "))
  
        if Student.valid_marks(marks):
            student.marks = marks
            print("Marks Updated Successfully")
        else:
            print("Invalid Marks")
    else:
        print("Student Not Found")


def delete_student():
    roll = int(input("Enter Roll Number : "))

    student = find_student(roll)

    if student:
        students.remove(student)
        Student.total_students -= 1
        print("Student Deleted Successfully")
    else:
        print("Student Not Found")


def show_topper():

    if len(students) == 0:
        print("No Student Records")
        return

    topper = students[0]

    for student in students:
        if student.marks > topper.marks:
            topper = student

    print("\nTopper Details")
    topper.display()

def menu():
    while True:

        print("\n**==============================**")
        print(" Student Management System")
        print("**==============================**")
        print("**1. Add Student**")
        print("**2. View Students**")
        print("**3. Search Student**")
        print("**4. Update Marks**")
        print("**5. Delete Student**")
        print("**6. Show Topper**")
        print("**7. Total Students**")               
        print("**8. Exit**") 
        

        
        choice = input("Enter your choice : ")
   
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
            print("Total Students :", Student.get_total_students())

        elif choice == "8":
            print("Thank You")     
            break
  
        else:
            print("Invalid Choice")

if __name__ == "__main__":
    menu() 

    