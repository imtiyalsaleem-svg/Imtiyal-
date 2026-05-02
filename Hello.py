class Student:
    def __init__(self, id, name, age, course, marks):
        self.id = id
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks


# 3 Students Record
s = []

# Student 1
s.append(Student(101, "Imtiyal", 20, "C++ Programming", 88.5))

# Student 2
s.append(Student(102, "Shan", 21, "C++ Programming", 79.0))

# Student 3
s.append(Student(103, "Usama Khan", 22, "C++ Programming", 91.0))


print("===== Student Record Management System =====\n")

for i in range(3):
    print(f"Student {i+1}")
    print(f"ID      : {s[i].id}")
    print(f"Name    : {s[i].name}")
    print(f"Age     : {s[i].age}")
    print(f"Course  : {s[i].course}")
    print(f"Marks   : {s[i].marks}")
    print("-----------------------------")