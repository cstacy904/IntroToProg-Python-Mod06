# ------------------------------------------------------------------------------------------ #
# Title: Assignment06_Starter
# Desc: This assignment demonstrates using functions
# with structured error handling
# Change Log: (Who, When, What)
#   RRoot,1/1/2030,Created Script
#   CStacy,8/3/2026,Modified Script
# ------------------------------------------------------------------------------------------ #
import json

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
# Define the Data Constants
# FILE_NAME: str = "Enrollments.csv"
FILE_NAME: str = "Enrollments.json"

# Define the Data Variables and constants
students: list = []  # a table of student data
menu_choice: str = ''  # Hold the choice made by the user.

#Create classes and Functions
class FileProcessor:
    """
    A collection of processing layer functions that work with Json files
    """
    @staticmethod
    def read_data_from_file(file_name: str, student_data: list):
        '''Read the data from the existing JSON file'''
        file= None

        try:
            file = open(file_name, "r")
            student_data = json.load(file)

        except Exception as e:
            IO.output_error_messages("There was a problem reading from the file.\n Please check that the file exists and is in JSON format.", e)

        finally:
            # Check if a file object exists and is still open
            if file is not None and file.closed == False:
                file.close()

        return student_data

    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        '''Write data to a file'''
        file= None

        try:
            file = open(FILE_NAME, "w")
            json.dump(student_data, file, indent=2)
            print("The following data was saved to file!")
            for student in student_data:
                print(f'Student {student["FirstName"]} '
                      f'{student["LastName"]} is enrolled in {student["CourseName"]}')

        except Exception as e:
            IO.output_error_messages("There was a problem writing to the file.\n Please check that the file is not open by another program.", e)

        finally:
            # Check if a file object exists and is still open
            if file is not None and file.closed == False:
                file.close()

    pass

class IO:
    """
    A collection of functions that present or gather user input and output
    """
    @staticmethod
    def output_error_messages(message: str,error: Exception=None):
        '''Print an error message to the console'''
        print(message, end='\n\n')
        if error is not None:
            print("-- Technical Error Message -- ")
            print(error.__doc__)
            print(error.__str__())

    @staticmethod
    def output_menu(menu: str):
        '''Present the menu of choices'''
        print()
        print(MENU)
        print()

    @staticmethod
    def input_menu_choice():
        '''Input the menu choice'''
        menu_choice = "0"
        try:
            menu_choice = input("What would you like to do: ")
            if menu_choice not in ("1","2","3","4"):  # Note these are strings
                raise Exception("Please, choose only 1, 2, 3, or 4")
        except Exception as e:
            IO.output_error_messages(e.__str__())  # Not passing the exception object to avoid the technical message

        return menu_choice

    @staticmethod
    def input_student_data(student_data: list):
        '''Input user data'''
        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError("The first name should not contain numbers.")
            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should not contain numbers.")
            course_name = input("Please enter the name of the course: ")
            student_data.append ( {"FirstName": student_first_name,
                            "LastName": student_last_name,
                            "CourseName": course_name})
            print(f"You have registered {student_first_name} {student_last_name} for {course_name}.")

        except ValueError as e:
            IO.output_error_messages("That value is not the correct type of data!", e)

        except Exception as e:
            IO.output_error_messages("There was a non-specific error!", e)

        return student_data

    @staticmethod
    def output_student_courses(student_data: list):
        '''Present the current data'''
        print("-" * 50)
        for student in student_data:
            print(f'Student {student["FirstName"]} {student["LastName"]} is enrolled in {student["CourseName"]}')
            print(f'{student["FirstName"]},{student["LastName"]},{student["CourseName"]}')
        print("-" * 50)

#Beginning of the main script
students= FileProcessor.read_data_from_file(file_name=FILE_NAME, student_data=students)

#Repeat the following tasks
while (True):
    IO.output_menu(menu=MENU) #Display the menu

    menu_choice= IO.input_menu_choice() #Request user to pick menu choice

    if menu_choice == "1": #Get user data
        students= IO.input_student_data(student_data=students)
        IO.output_student_courses(student_data=students) #Show what was just input
        continue

    elif menu_choice == "2": #Show current data
        IO.output_student_courses(student_data=students)
        continue

    elif menu_choice == "3": #Write data to file
        FileProcessor.write_data_to_file(file_name=FILE_NAME, student_data=students)
        continue

    elif menu_choice == "4": #End program
        break

    else:
        print("Please only choose option 1, 2, or 3")

print("Program Ended")
