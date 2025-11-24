# Employee Payroll System 

## 📂 Folder Structure
```
PayrollProject/
├── app.py
├── README.md
├── data/
│   └── employees.csv
├── models/
│   ├── __init__.py
│   └── employee.py
├── services/
│   ├── __init__.py
│   ├── loader.py
│   ├── analyzer.py
│   └── reporter.py
└── utils/
    ├── __init__.py
    └── salary_utils.py
```

## 📘 What Each Folder & File Does

### ▶ app.py  
Main file of the project.  
Runs the whole program:
1. Loads employee data  
2. Calculates payroll  
3. Prints payroll report  

### 📁 data/  
Contains input files.  
- **employees.csv** → The list of employees with hours and hourly rate.

### 📁 models/  
Defines the structure of data (like blueprints).  
- **employee.py** → The Employee class that stores ID, name, hours worked, etc.

### 📁 services/  
Contains logic and processing code.  
- **loader.py** → Reads the CSV file and creates Employee objects  
- **analyzer.py** → Calculates salary = hours × rate  
- **reporter.py** → Prints the payroll neatly

### 📁 utils/  
Contains helper functions.  
- **salary_utils.py** → Bonus calculator (extra feature)

---

## ▶️ How to Run

### 1. No extra installation required  
Python built-in libraries only.

### 2. Run the project:
```
python app.py
```

---

## 📄 CSV Format (employees.csv)
```
id,name,position,hours_worked,hourly_rate
1,John Doe,Developer,40,50
2,Jane Doe,Designer,35,45
```

---

## ✅ Features  
- Load employee data  
- Calculate payroll  
- Print clean report  
- Simple & beginner-friendly  

