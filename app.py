from services.loader import load_employees
from services.analyzer import calculate_payroll
from services.reporter import print_payroll_report

def main():
    employees = load_employees('data/employees.csv')
    payroll = calculate_payroll(employees)
    print_payroll_report(payroll)

if __name__ == '__main__':
    main()
