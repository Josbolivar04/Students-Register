from Save import *

students=load_students()

while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Register student")
        print("2. List students")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Exit")

        option = input("\nSelect an option (1-6): ")

        if option == "1":
            student_register(students)
        elif option == "2":
            list_students(students)
        elif option == "3":
            search_student(students)
        elif option == "4":
            update_student(students)
        elif option == "5":
            delete_student(students)
        elif option == "6":
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid option, please try again.")
            

    
           
            
        
            
             
       

