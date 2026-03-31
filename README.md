Student Management System with Data Persistence

This is a console-based application developed in Python designed for educational administrative assistants. It allows for the efficient management of student records, including creating, reading, updating, and deleting (CRUD) information with data persistence.
Features
The system provides the following core functionalities (p. 1):

    Register Students: Add new students with a unique ID, name, age, course/program, and status (active/inactive).
    View All Students: Display a complete list of registered students.
    Search Students: Find a specific student using their ID or Name.
    Update Information: Modify existing student details.
    Delete Records: Remove student entries from the system.
    Data Persistence: Save and load student data from external files (JSON/CSV/TXT) to maintain information between sessions (p. 2).

Requirements

    Python 3.x
    No external libraries are required (uses standard built-in modules).

How to Run the Program

    Ensure you have Python installed on your system.
    Download or clone the project files.
    Open your terminal or command prompt.
    Navigate to the project directory.
    Run the main script using:

To add a student:

    Select option 1.
    Enter the ID (e.g., 101).
    Enter the Name (e.g., John Doe).
    Enter Age, Course, and Status.
    The system will confirm the registration and save the data.

Project Structure

    Main Script: Contains the logic for the interactive menu and program execution.
    Functions: Modular design where each feature is encapsulated in specific functions with parameters and return values (p. 2).
    Data Storage: Uses lists and dictionaries for memory management and file handling for persistence (p. 1).

Technical Implementation Notes

    Language: The entire project (code, comments, and interface) is written in English (p. 3).
    Error Handling: Includes basic validation to prevent the program from crashing due to invalid user inputs (p. 3).
    Clean Code: Follows PEP 8 guidelines for readability and organization (p. 2).
