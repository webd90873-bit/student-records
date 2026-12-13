
records = {}

while True:
    print("\n===== Student Records Management System =====")
    print("A. Add Student")
    print("V. View All Students")
    print("S. Search Student")
    print("Q. Quit")

    choice = input("Enter your choice: ").lower()

    if choice == 'a':
        roll_no = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")
        marks = input("Enter Student Marks: ")

        records[roll_no] = {
            "Name": name,
            "Marks": marks
        }

        print("Student record added successfully!")

    elif choice == 'v':
        if records:
            print("\n===== All Student Records =====")

            for roll_no, details in records.items():
                print("Roll Number:", roll_no)
                print("Name:", details["Name"])
                print("Marks:", details["Marks"])
                print("----------------------")
        else:
            print("No student records available.")

    elif choice == 's':
        roll_no = input("Enter Roll Number to Search: ")

        student = records.get(roll_no)

        if student:
            print("\nStudent Found!")
            print("Roll Number:", roll_no)
            print("Name:", student["Name"])
            print("Marks:", student["Marks"])
        else:
            print("Not Found")

    elif choice == 'q':
        print("Thank you! Program terminated.")
        break

    else:
        print("Invalid choice! Please try again.")
