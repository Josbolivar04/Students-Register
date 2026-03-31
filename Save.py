import json
import os

file_path = "data/students.json"

def load_students():
    # Check if the file exists before attempting to open it
    if not os.path.exists(file_path):
        return []
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)

def save_students(students):
    """
    Save the full student list into the JSON file.
    """
    with open(file_path, "w", encoding="utf-8") as file:  # Open file in write mode
        json.dump(students, file, ensure_ascii=False, indent=4)

def find_student_by_id(students, student_id):
    # Iteramos por la lista
    for student in students:  
        # Convertimos ambos a str() para asegurar que la comparación sea exitosa
        if str(student["ID"]) == str(student_id):
            return student
    return None # Si termina el ciclo y no encuentra nada


def student_register(students):
    while True:
        # 1. Validate ID
        try:
            student_id = int(input("Enter student ID: "))
            if student_id < 0:
                print("ID cannot be negative")
                continue # Go back to the start of the while loop to ask for the ID again
            
            # Check if the ID already exists in the list of dictionaries
            if any(s['ID'] == student_id for s in students):
                print("Error: this ID already exists, please verify")
                continue
        except ValueError:
            print("Error: you must enter numerical data only")
            continue

        # 2. Ask for Name 
        name = input("Enter student's full name: ")

        # 3. Validate Age
        try:
            age = int(input("Enter student's age: "))
            if age < 0:
                print("Age cannot be negative")
                continue
        except ValueError:
            print("You must enter numerical values only.")
            continue

        # 4. Remaining data
        course = input("Enter student's program: ")
        status = input("Enter student's status (active/inactive): ").lower()

        # 5. Create the record and save (IMPORTANT: outside the try blocks)
        student_record = {
            "ID": student_id,
            "Name": name,
            "Age": age,
            "Program": course,
            "Status": "Active" if status.lower() == "active" else "Inactive"
        }
        
        students.append(student_record)
        save_students(students)
        
        print(f"User {name} registered successfully!")
        return students # End the function and return the updated list
      
        
def list_students(students):
    
    print("\n-----Students list-----")
    
    if len(students) == 0:
        print("No students registered")
        return
    
    for student in students:
        print(f"ID: {student['ID']}")
        print(f"Name: {student['Name']}")
        print(f"Age: {student['Age']}")
        print(f"Program: {student['Program']}")
        print(f"Status: {student['Status']}")
        
   
def search_student(students):
   print("\n-----Search student-----")
   print("1. Search by ID")
   print("2. Search by name")

   option = input("Choose an option: ")

   if option == "1":
       student_id= (input("Enter student ID: ")).strip()
       # IMPORTANT: Pass the input string to the finder function
       found_student = find_student_by_id(students, student_id)

       if found_student is None:
           print("Student not found")
       else:
           print("\nStudent found:")
           # Displaying information more clearly
           print(f"ID: {found_student['ID']}")
           print(f"Name: {found_student['Name']}")
           print(f"Program: {found_student['Program']}")
           print(f"Status: {'Active' if found_student['Status'] else 'Inactive'}")
    
   elif option == "2":
       name = input("Enter student name: ").lower()
       found = False

       for student in students:
           if student["Name"].lower() == name:
               print(student)
               found = True

       if not found:
         print("Student not found.")
    
   else:
       print("Invalid option")

def update_student(students):
    print("\n-----Update student-----")

    student_id = ((input("Enter student ID: "))).strip()
    found_student = find_student_by_id(students, student_id)
    if found_student is None:
        print("Student not found.")
        return
    
    new_name = input(f"New name ({found_student['Name']}): ").strip().lower()
    new_age = input(f"New age ({found_student['Age']}): ").strip()
    new_program = input(f"New program ({found_student['Program']}): ").strip().lower()
    new_status = input(f"New status ({found_student['Status']}): ").strip().lower()

    if new_name != "":
        found_student["Name"] = new_name

    if new_age != "":
        if new_age.isdigit():
            found_student["Age"] = int(new_age)
        else:
            print("Invalid age")

    if new_program != "":
        found_student["Program"] = new_program

    if new_status != "":
        found_student["Status"] = new_status

    # Save changes to the file
    save_students(students)
    print("Changes saved successfully")

def delete_student(students):
     print("\n-----Delete student-----")

     student_id = (input("Enter student ID: ")).strip()
     found_student = find_student_by_id(students, student_id)

     if found_student is None:
         print("Student not found")
         return
     
     # Remove student from the list
     students.remove(found_student)
     # Save the updated list to the file
     save_students(students)

     print("Student deleted successfully")