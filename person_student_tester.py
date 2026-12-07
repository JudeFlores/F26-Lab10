from student import Student
from person import Person

def main():
    p = Person("Alice", 40)
    p.display_info()
    s = Student("Bob", 20, "S12345")
    s.display_student_info()


    
if __name__ == "__main__":
    main()