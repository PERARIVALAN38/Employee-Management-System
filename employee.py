# pip install mysql-connector-python
# pip install tabulate

import mysql.connector # type: ignore
from tabulate import tabulate # type: ignore

con = mysql.connector.connect(host="localhost", user="root", 
                              password="842004", database="employee_db")

def add_employee():
    name = input("Enter Name: ")
    department = input("Enter Department: ")
    salary = int(input("Enter Salary: "))
    contact = input("Enter Contact: ")
    email = input("Enter Email: ")

    res = con.cursor()
    sql = "insert into employees (name,department,salary,contact,email) values (%s,%s,%s,%s,%s)"
    res.execute(sql, (name, department, salary, contact, email))
    con.commit()
    print("\n")
    print("Record Added Successfully")

def view_employee():
    res = con.cursor()
    sql = "SELECT * from employees"
    res.execute(sql)
    result = res.fetchall()
    print("\n")
    print(tabulate(result, headers=["ID", "NAME", "DEPARTMENT", "SALARY","CONTACT","EMAIL"]))
    #print(tabulate(result, headers=["ID", "NAME", "DEPARTMENT", "SALARY","CONTACT","EMAIL"],tablefmt="github"))
    #print(tabulate(result, headers=["ID", "NAME", "DEPARTMENT", "SALARY","CONTACT","EMAIL"],tablefmt="grid"))
    #print(tabulate(result, headers=["ID", "NAME", "DEPARTMENT", "SALARY","CONTACT","EMAIL"],tablefmt="presto"))

def update_employee():
    print("1.Name")
    print("2.Department")
    print("3.Salary")
    print("4.Contact")
    print("5.Email")
    option = int(input("\nWhich field you want to update?:"))
    if option == 1:
        id = input("Enter Your ID:")
        name = input("Enter Your Name:")
        cur = con.cursor()
        sql = "UPDATE employees set name=%s where id=%s"
        cur.execute(sql, (name, id))
        con.commit()
        view_employee()
        print("\n")
        print("Update Successfully")
    elif option == 2:
        id = input("Enter Your ID:")
        department = input("Enter Your Department:")
        cur = con.cursor()
        sql = "UPDATE employees set department=%s where id=%s"
        cur.execute(sql, (department, id))
        con.commit()
        view_employee()
        print("\n")
        print("Update Successfully")
    elif option == 3:
        id = input("Enter Your ID:")
        salary = int(input("Enter Your Salary:"))
        cur = con.cursor()
        sql = "UPDATE employees set salary=%s where id=%s"
        cur.execute(sql, (salary, id))
        con.commit()
        view_employee()
        print("\n")
        print("Update Successfully")
    elif option == 4:
        id = input("Enter Your ID:")
        contact = input("Enter Your Contact:")
        cur = con.cursor()
        sql = "UPDATE employees set contact=%s where id=%s"
        cur.execute(sql, (contact, id))
        con.commit()
        view_employee()
        print("\n")
        print("Update Successfully")
    elif option == 5:
        id = input("Enter Your ID:")
        email = input("Enter Your Email:")
        cur = con.cursor()
        sql = "UPDATE employees set email=%s where id=%s"
        cur.execute(sql, (email, id))
        con.commit()
        view_employee()
        print("\n")
        print("Update Successfully")
    else:
        print("Invalid Option")

def delete_employee():
    id = input("Enter Your ID to Delete:")
    cur = con.cursor()
    sql = "DELETE from employees where id=%s"
    cur.execute(sql, (id,))
    con.commit()
    print("\n")
    print("Record Deleted Successfully")
def exit_program():
    print("Exiting Program...")
    con.close()
    exit()
while True:
    print("\n--- Employee Management System ---")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_employee()
    elif choice == 2:
        view_employee()
    elif choice == 3:
        update_employee()
    elif choice == 4:
        delete_employee()
    elif choice == 5:
        exit_program()
    else:
        print("Invalid Option...!!!")