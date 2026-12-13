
# Initial user data

username = ["hafsa"]
username.append("fatima")
username.append("sana")

password = ["hafsa123"]
password.append("fatima123")
password.append("sana123")

email = ["hafsa123@gmail.com"]
email.append("fatima123@gmail.com")
email.append("sana123@gmail.com")


# Main Menu

while True:

    print("\nWelcome to Sign-In System")
    print("1. Sign Up")
    print("2. Sign In")
    print("3. Exit")

    option = input("Choose your option: ")

    # Sign Up

    if option == "1":

        print("\n--- Sign Up ---")

        input_username = input("Enter your username: ")
        input_email = input("Enter your email: ")
        input_password = input("Enter your password: ")

        if input_username in username:
            print("Username already exists!")

        elif input_email in email:
            print("Email already registered!")

        elif input_username == "" or input_email == "" or input_password == "":
            print("All fields are required!")

        elif len(input_password) < 8:
            print("Password must contain at least 8 characters.")

        else:
            username.append(input_username)
            email.append(input_email)
            password.append(input_password)

            print("Registration successful!")

    # Sign In

    elif option == "2":

        print("\n--- Sign In ---")

        input_username = input("Enter your username: ")

        if input_username in username:

            index = username.index(input_username)

            input_password = input("Enter your password: ")

            if input_password == password[index]:

                print("Login successful!")
                print("Welcome", input_username)
                print("Your email is:", email[index])

            else:
                print("Incorrect password.")

        else:
            print("Username not found.")

    # Exit

    elif option == "3":

        print("Thank you for using our system!")
        break

    # Invalid Option

    else:
        print("Invalid option. Please choose 1, 2, or 3.")
