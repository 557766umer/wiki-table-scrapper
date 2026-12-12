
class student:

    def __init__(self, name, age, Grade):
        self.name = name
        self.age = age
        self.Grade = Grade

    def info(self):
        return f"Student: {self.name}, Age: {self.age}, Grade: {self.Grade}"


class oldstudent(student):
    def __init__(self, name, age, Grade):
        super().__init__(name, age, Grade)
        self.GraduationYear = 2024
        self.__rollnumber = 12345  # private attribute
        self.__age = 21
    def intro(self):
        return f"welcome {self.name}, class of {self.GraduationYear}"

    def get__rollno(self):
        return self.__rollnumber

    def get__age(self):
        return self.__age

c1 = student("Alice", 20, "A")
c2 = student("Bob", 22, "B")
print(c1.info())
print(c2.info())
old_c1 = oldstudent("Charlie", 21, "A+")
print(old_c1.info())
print(old_c1.intro())
print(old_c1.get__rollno())
print(old_c1.get__age())