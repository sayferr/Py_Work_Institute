class Student:
    #4
    university = "Unknow University"

    #1
    def __init__(self, name, age, grades=None):
        self.name = name

        self._age = None
        self.age = age

        if grades is None:
            self.grades = []
        else:
            self.grades = grades

    #2
    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if 16 <= value <= 100:
            self._age = value
        else:
            print("Invalid age")

    #3
    def add_grade(self, grade):
        self.grades.append(grade)

    def average_grade(self):
        if not self.grades:
            return None
        return sum(self.grades) / len(self.grades)

    def info(self):
        return(
            f'Name: {self.name}\n' 
            f'Age: {self.age}\n' 
            f'Grades: {self.grades}\n'
        )

    #5
    @staticmethod
    def is_passing(grade):
        return grade >= 3


s1 = Student("John", 23)
print(s1.info())

s1.add_grade(5)
s1.add_grade(3)
s1.add_grade(4)

print("Grade: ", s1.average_grade())

s1.age = 17
s1.age = 20

print(s1.info())

print("University: ", Student.university)

Student.university = "Oxford"
print("University: ", Student.university)

print("Grade 2: ", Student.is_passing(2))
print("Grade 5: ", Student.is_passing(5))