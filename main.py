from student import StudentManagement


def main():
    """
    Main function to start the Student Management System.
    """

    sms = StudentManagement()

    while True:
        print("\n==============================")
        print(" Student Management System")
        print("==============================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Display Topper")
        print("7. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                sms.add_student()

            elif choice == 2:
                sms.view_students()

            elif choice == 3:
                sms.search_student()

            elif choice == 4:
                sms.update_marks()

            elif choice == 5:
                sms.delete_student()

            elif choice == 6:
                sms.show_topper()

            elif choice == 7:
                print("\nThank You! Exiting Student Management System.")
                break

            else:
                print("Invalid Choice! Please enter a number between 1 and 7.")

        except ValueError:
            print("Please enter a valid numeric choice.")


if __name__ == "__main__":
    main()
