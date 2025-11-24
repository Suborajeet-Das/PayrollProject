import csv
from models.employee import Employee

def load_employees(path):
    employees = []
    with open(path, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            employees.append(Employee(
                row['id'],
                row['name'],
                row['position'],
                float(row['hours_worked']),
                float(row['hourly_rate'])
            ))
    return employees
