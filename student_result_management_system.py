def calculate_grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "Fail"


def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    marks = []
    for i in range(3):
        mark = int(input(f"Enter marks of subject {i+1}: "))
        marks.append(mark)

    total = sum(marks)
    percentage = total / 3
    grade = calculate_grade(percentage)

    with open("students.txt", "a") as file:
        file.write(f"{roll},{name},{marks},{total},{percentage},{grade}\n")

    print("✅ Student added successfully!")


def view_students():
    print("\n📋 Student Records")
    try:
        with open("students.txt", "r") as file:
            for line in file:
                roll, name, marks, total, percent, grade = line.strip().split(",")
                print(f"Roll: {roll} | Name: {name} | Total: {total} | %: {percent} | Grade: {grade}")
    except FileNotFoundError:
        print("No records found.")


def menu():
    while True:
        print("\n🎓 Student Result Management System")
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            print("👋 Exiting...")
            break
        else:
            print("❌ Invalid choice")


menu()
