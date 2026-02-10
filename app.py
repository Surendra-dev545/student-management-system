# Student Management System using Python (CRUD)

students = []

def add_student(name, age):
    student = {"name": name, "age": age}
    students.append(student)
    print("Student added successfully!")

def view_students():
    print("\nStudent List:")
    for s in students:
        print(s)

def update_student(name, new_age):
    for s in students:
        if s["name"] == name:
            s["age"] = new_age
            print("Student updated!")

def delete_student(name):
    global students
    students = [s for s in students if s["name"] != name]
    print("Student deleted!")

# Sample operations
add_student("Ravi", 20)
add_student("Anu", 22)
view_students()
update_student("Ravi", 21)
delete_student("Anu")
view_students()
