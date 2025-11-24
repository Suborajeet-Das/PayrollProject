def calculate_payroll(employees):
    payroll = []
    for emp in employees:
        total_pay = emp.hours_worked * emp.hourly_rate
        payroll.append((emp.name, emp.position, total_pay))
    return payroll
