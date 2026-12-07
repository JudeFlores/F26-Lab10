from person import Person

class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
    def display_student_info(self):
        print(f"Name: {self.name}, Age: {self.age}, ID: {self.student_id}")