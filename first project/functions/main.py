from functions import load_students, save_students, create_student, list_students,  update_student, delete_student, search_students, sort_students
def main():
    students = load_students()
    while True:
        print("\nStudent Management System")
        print("1. Create Student")
        print("2. List Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Search Students")
        print("6. Sort Students")
        print("7. Exit")    
        choice = input("Choose an option: ").strip()
        match choice:
            case "1":
                create_student(students)
            case "2":
                list_students(students)
            case "3":
                update_student(students)
            case "4":
                delete_student(students)
            case "5":
                search_students(students)
            case "6":
                sort_students(students)
            case "7":
                print("Exiting...")
                break
            case _:
                print("Invalid choice. Please try again.")
        


if __name__ == "__main__":
    main()
