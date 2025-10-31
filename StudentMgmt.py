import os
import sqlite3
import msvcrt
import sys


# ===================== DATABASE SETUP =====================
def initialize_database():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS admin(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL  
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            grade TEXT NOT NULL,
            gender TEXT NOT NULL,
            dob TEXT NOT NULL,
            degree TEXT NOT NULL,
            branch TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()


# ===================== PASSWORD INPUT (HIDDEN) =====================
def input_password(prompt="Enter Password: "):
    print(prompt, end="", flush=True)
    password = ""
    while True:
        char = msvcrt.getwch()
        if char in ['\r', '\n']:
            print()
            break
        elif char == '\b':
            if password:
                sys.stdout.write('\b \b')
                sys.stdout.flush()
                password = password[:-1]
        else:
            sys.stdout.write("*")
            sys.stdout.flush()
            password += char
    return password


# ===================== ADMIN SETUP =====================
def create_admin_if_not_exist():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM admin")
    existing_admin = cursor.fetchone()
    if not existing_admin:
        print("\n==== Admin Setup ====")
        username = input("Create Admin Username: ")
        password = input_password("Create Admin Password: ")
        cursor.execute("INSERT INTO admin(username, password) VALUES(?, ?)", (username, password))
        conn.commit()
        print("\nAdmin Created Successfully!\n")
    conn.close()


# ===================== ADMIN LOGIN =====================
def admin_login():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    username = input("Enter Username: ")
    password = input("Enter Password: ")
    cursor.execute("SELECT * FROM admin WHERE username=? AND password=?", (username, password))
    admin = cursor.fetchone()
    conn.close()
    if admin:
        print("\nLogin Successful!\n")
        return True
    else:
        print("\nInvalid Credentials. Try Again.\n")
        return False


# ===================== ADD STUDENT =====================
def add_Student():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    print("\n==== Add New Student ====")
    student_id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    grade = input("Enter Grade: ")
    gender = input("Enter Gender (Male/Female): ")
    dob = input("Enter Date of Birth (DD-MM-YYYY): ")
    degree = input("Enter Degree: ")
    branch = input("Enter Branch: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    try:
        cursor.execute('''
            INSERT INTO students(student_id, name, grade, gender, dob, degree, branch, phone, email)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (student_id, name, grade, gender, dob, degree, branch, phone, email))
        conn.commit()
        print("\nStudent Added Successfully!\n")
    except sqlite3.IntegrityError:
        print("\nError: Student ID already exists.\n")

    conn.close()


# ===================== VIEW STUDENTS =====================
def View_Student():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    print("\n==== Student Records ====")
    if not students:
        print("No student records found.\n")
    else:
        print(f"{'ID':<5} {'Student ID':<12} {'Name':<20} {'Grade':<8} {'Gender':<8} {'DOB':<12} {'Degree':<10} {'Branch':<10} {'Phone':<12} {'Email'}")
        print("-" * 110)
        for s in students:
            print(f"{s[0]:<5} {s[1]:<12} {s[2]:<20} {s[3]:<8} {s[4]:<8} {s[5]:<12} {s[6]:<10} {s[7]:<10} {s[8]:<12} {s[9]}")

    conn.close()


# ===================== UPDATE STUDENT =====================
def Update_Student():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    student_id = input("\nEnter Student ID to Update: ")
    cursor.execute("SELECT * FROM students WHERE student_id=?", (student_id,))
    student = cursor.fetchone()

    if student:
        print("\nLeave field empty if you don't want to change it.")
        name = input(f"Enter Name [{student[2]}]: ") or student[2]
        grade = input(f"Enter Grade [{student[3]}]: ") or student[3]
        gender = input(f"Enter Gender [{student[4]}]: ") or student[4]
        dob = input(f"Enter DOB [{student[5]}]: ") or student[5]
        degree = input(f"Enter Degree [{student[6]}]: ") or student[6]
        branch = input(f"Enter Branch [{student[7]}]: ") or student[7]
        phone = input(f"Enter Phone [{student[8]}]: ") or student[8]
        email = input(f"Enter Email [{student[9]}]: ") or student[9]

        cursor.execute('''
            UPDATE students
            SET name=?, grade=?, gender=?, dob=?, degree=?, branch=?, phone=?, email=?
            WHERE student_id=?
        ''', (name, grade, gender, dob, degree, branch, phone, email, student_id))
        conn.commit()
        print("\nStudent Record Updated Successfully!\n")
    else:
        print("\nStudent Not Found.\n")

    conn.close()


# ===================== DELETE STUDENT =====================
def Delete_Student():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    student_id = input("\nEnter Student ID to Delete: ")

    cursor.execute("SELECT * FROM students WHERE student_id=?", (student_id,))
    student = cursor.fetchone()

    if student:
        confirm = input(f"Are you sure you want to delete '{student[2]}' (y/n)? ")
        if confirm.lower() == 'y':
            cursor.execute("DELETE FROM students WHERE student_id=?", (student_id,))
            conn.commit()
            print("\nStudent Deleted Successfully!\n")
        else:
            print("\nDeletion Cancelled.\n")
    else:
        print("\nStudent Not Found.\n")

    conn.close()


# ===================== MENU DISPLAY =====================
def show_menu():
    while True:
        print("\n" + "=" * 50)
        print("             MAIN MENU             ")
        print("=" * 50)
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Logout / Quit")
        print("=" * 50)

        choice = input("Enter your choice (1-5): ")
        if choice == "1":
            add_Student()
        elif choice == "2":
            View_Student()
        elif choice == "3":
            Update_Student()
        elif choice == "4":
            Delete_Student()
        elif choice == "5":
            print("\nLogging Out... Goodbye!\n")
            break
        else:
            print("Invalid Choice. Please enter a valid option.")


# ===================== UTILITY FUNCTIONS =====================
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def show_heading():
    print("=" * 50)
    print("          STUDENT MANAGEMENT SYSTEM          ")
    print("=" * 50)
    print("\n")


# ===================== MAIN PROGRAM =====================
def main():
    clear_screen()
    show_heading()
    initialize_database()
    create_admin_if_not_exist()

    while True:
        if admin_login():
            show_menu()
            break


if __name__ == "__main__":
    main()
