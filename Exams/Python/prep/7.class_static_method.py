class Student:
    college = "IMCC"

    @classmethod 
    def change_college(cls, name):
        cls.college = name

    @staticmethod
    def pass_marks(marks):
        return marks >= 40

print(Student.college)
Student.change_college("AGC")
print(Student.college)
print("40 pass marks :", Student.pass_marks(40))