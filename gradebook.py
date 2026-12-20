
import csv

def add_student():

    try:
        name = input("Enter student name: ")

        math = float(input("Enter Math marks: "))
        english = float(input("Enter English marks: "))
        computer = float(input("Enter Computer marks: "))

        if not all(0 <= mark <= 100 for mark in [math, english, computer]):
            print("Marks must be between 0 and 100!")
            return

        average = (math + english + computer) / 3

        if average >= 80:
            grade = "A"
        elif average >= 70:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 50:
            grade = "D"
        else:
            grade = "F"

        with open("grades.csv", "a", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([name, math, english, computer, average, grade])

        print("Student saved successfully!")
        print("Average:", average)
        print("Grade:", grade)

    except ValueError:
        print("Please enter numbers for marks!")

    except FileNotFoundError:
        print("File not found!")

    finally:
        print("Operation completed.")


def show_students():

    try:
        with open("grades.csv", "r") as file:

            reader = csv.reader(file)

            for row in reader:
                print(row)

    except FileNotFoundError:
        print("No gradebook file found. Add a student first.")


add_student()
show_students()
