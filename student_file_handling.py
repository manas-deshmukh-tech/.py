filename = "students.txt"
while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        name = input("Enter student name: ")
        roll = input("Enter roll number: ")
        marks = input("Enter marks: ")
        with open(filename, "a") as file:
            file.write(f"{roll}, {name}, {marks}\n")
        print("Student record saved!")
    elif choice == "2":
        try:
            with open(filename, "r") as file:
                print("\nStudent Records:")
                print(file.read())
        except FileNotFoundError:
            print("No student records found.")
    elif choice == "3":
        print("Program ended.")
        break
    else:
        print("Invalid choice!")
