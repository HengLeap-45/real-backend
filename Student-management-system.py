print("====Student Management System====")
# display menu
information_student =[]

while True:
 num_students= {}
 print("1. Add Student.")
 print("2. Display all Students.")
 print("3. Search for Student by Id. ")
 print("4. Update Student information. ")
 print("5. Delete Student.")
 print("6. Calculate the Average age of students.")
 print("7. Exit the program.")

 input_choice = int(input("Enter your choice (1-7): "))
 if input_choice == 1:
    num_students = int(input("Enter the number of students to add: "))
    for i in range(num_students):
        student_id = input("Enter Student ID:")
        student_name = input("Enter Student Name:")
        student_Age  = input("Enter Student Age:")
        student_gender = input("Enter Student Gender:")
        student_phone =input("Enter Student Phone:")
        student = {
            "id": student_id,
            "name": student_name,
            "age": student_Age,
            "gender": student_gender,
            "phone": student_phone
        }
        information_student.append(student)
        print("The student has been added successfully.")
 elif input_choice == 2:
    for student in information_student:
        print(f"ID: {student['id']}, Name: {student['name']}, Age: {student['age']}, Gender: {student['gender']}, Phone: {student['phone']}")
 elif input_choice == 3:
    found = False
    search_id =input("Enter the Student ID to search: ")

    for student in information_student:
        if student['id'] == search_id:
            print(f"ID: {student['id']}, Name: {student['name']}, Age: {student['age']}, Gender: {student['gender']}, Phone: {student['phone']}")
            found = True
    if not found:
        print("Student not found.")
