# STUDENT MANAGMENT SYSTEM
print("STUDENT MANAGMENT SYSTEM".center(50))
menu = {1 : "Add Student", 2 : "View All Student", 3 : "Search Student", 4 : "Calculate Grade", 5 : "Show Top Student", 6 : "Delete Student", 7 : "Exit"}
for key, value in menu.items():
    print(f"{key} : {value}")
try:
    menu_num = int(input("Enter Menue No: "))
except ValueError:
    print("Thats not a number!")
if menu_num == 1:
    class student:
        def __init__(self, name, rollno, marks):
            self.name = name
            self.rollno = rollno
            self.marks = marks
        def info(self):
            print(self.name)
            print(self.rollno)
            print(self.marks)
    

    class user:
        name = input("Enter Name: ")
        try:
            rollno = int(input("Enter Roll_Number: "))
        except ValueError:
            print("Thats not a number")
        try:
            marks = int(input("Enter Marks: "))
        except ValueError:
            print("Thats not a number")
    user1 = user()
    st1 = student(user1.name, user1.rollno, user1.marks)

    try:
        with open("student.txt", 'x') as file:
            file.write("STUDENT MANAGMENT SYSTEM")
    except:
        with open("student.txt", 'a') as file:
            file.write(f"\n{user1.name} : {user1.rollno} : {user1.marks}\n")
    with open("student.txt") as studentfile:
        print(studentfile.readlines()) 
else:
    print("Exit")       