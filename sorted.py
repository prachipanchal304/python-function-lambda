def get_age(student):
    return student[1]

num_students = int(input("Enter number of students: "))

students = []
for i in range(num_students):
    name = input(f"Enter name of student {i+1}: ")
    age = int(input(f"Enter age of {name}: "))
    students.append((name, age))

for i in range(len(students)):
    for j in range(0, len(students)-i-1):
        if get_age(students[j]) > get_age(students[j+1]):
            students[j], students[j+1] = students[j+1], students[j]

print("Students sorted by age:", students)