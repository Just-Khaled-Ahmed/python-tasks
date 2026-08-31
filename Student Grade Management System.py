class Student:
    def __init__(self,name,id,age):
        self.name=name
        self.id=id
        self.age=age
        self.grades=[]
    def add_grade(self,grade):  
        self.grades.append(grade)
    def average(self):
        if len(self.grades)==0:
            return 0
        else:
            summ=0
            for grade in self.grades:
                 summ+=grade
            return summ/len(self.grades)
    def highest_grade(self):
        if not self.grades:
            return "There's no grades yet"
        else:
            highest=self.grades[0]
            for grade in self.grades[1:]:
                if grade>highest:
                    highest=grade
            return highest
    def lowest_grade(self):
        
        if not self.grades:
            return "There's no grades yet"
        else:
            lowest=self.grades[0]
            for grade in self.grades[1:]:
                 if grade<lowest:
                      lowest=grade
            return lowest
    def is_passed(self):
        return self.average()>=60
    def display_info(self):
        print(f"ID: {self.id}\n",f"name: {self.name}\n",f"age: {self.age}\n",f"grades: {self.grades}")
        print(f"average: {self.average()}\n",f"status {"passed" if self.is_passed() else"failed"}")
        print(f"Highest grade: {self.highest_grade()}\n",f"Lowest grade: {self.lowest_grade()}")

def display_menu():
     print("========MENU=======")
     print("1.Add Student")
     print("2.show Students")
     print("3.Add Grade")
     print("4.show Student Report")
     print("5.Delete Student")
     print("6.Exit")
def add_student(students):
    name=input("Enter student's name: ")
    id=int(input("Enter student's ID: "))
    for student in students:
        if id == student.id:
            print("This ID is already exists")
            return
    if id<0:
        print("invalid id")
        return
    age=int(input("Enter student's age: "))
    if age<10 or age>100:
        print("invalid age")
        return
    student=Student(name,id,age)
    students.append(student)
    print("Student added successfully")
def add_grade(students):
    id=int(input("Enter the ID of the student: "))
    grade=int(input("Enter the grade: "))
    found=False
    for student in students:
        if id==student.id:
            if grade<0 or grade>100:
                print("invalid grade")
                return
            student.add_grade(grade)
            found=True
            print("Grade added succesfully")
            break
    if not found:
        print("Student not found")
def delete_student(students):
    id=int(input("Enter student's ID you want to delete: "))
    found=False
    for student in students:
        if id == student.id:
            found=True
            students.remove(student)
            print("Student has been deleted")
            break
    if not found:
        print("Student not found")   
def show_student_report(students):
    id=int(input("Enter the student's id: "))
    found=False
    for student in students:
        if id==student.id:
            student.display_info()
            found=True
    if not found:
        print("Student not found")    

def show_students(students):
    for student in students:
        print(f"ID: {student.id} | Name: {student.name} ")
    if not students:
        print("No students added yet")
    
def main():
    students=[]
    while True:
        display_menu()
        choice=input("Enter your choice: ")
        match choice:
            case "1":
                add_student(students)
            case "2":
                show_students(students)
            case "3":
                add_grade(students)
            case "4":
                show_student_report(students)
            case "5":
                delete_student(students)
            case "6":
                print("=====Exit======")
                break
            case _:
                print("Invalid choice")
                
        
if __name__=="__main__":
     main()

        

        
    
    

    
    