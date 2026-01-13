Employee Management System (Python + MySQL)

A console-based Employee Management System built using Python and MySQL. This project allows users to perform basic CRUD (Create, Read, Update, Delete) operations on employee records through a simple menu-driven interface.

📌 Features

Add new employee records

View all employees in a formatted table

Update employee details (Name, Department, Salary, Contact, Email)

Delete employee records

Persistent data storage using MySQL

Clean tabular display using tabulate

🛠 Technologies Used

Python 3

MySQL

mysql-connector-python

tabulate

```
📦 Requirements

Install the required Python packages:

pip install mysql-connector-python

pip install tabulate

```

🗄 Database Setup

Create the database and table in MySQL before running the program:

```
CREATE DATABASE employee_db;

USE employee_db;

CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    department VARCHAR(100),
    salary INT,
    contact VARCHAR(20),
    email VARCHAR(100)
);
```

Update the database credentials in the code if needed:

```
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",
    database="employee_db"
)
```

▶️ How to Run

Clone the repository or download the source code

Ensure MySQL server is running

Configure database credentials

Run the Python script:

python employee_management.py

📋 Menu Options

1. Add Employee

2. View Employees

3. Update Employee

4. Delete Employee

5. Exit

📊 Sample Output

Employee data is displayed in a structured table format using tabulate:

```

+----+--------+-------------+--------+-----------+-------------------+
| ID | NAME   | DEPARTMENT  | SALARY | CONTACT   | EMAIL             |
+----+--------+-------------+--------+-----------+-------------------+

```

🚀 Future Enhancements

Input validation and error handling

Search employee by ID or name

User authentication

GUI or Web-based interface

📄 License

This project is open-source and free to use for learning and educational purposes.