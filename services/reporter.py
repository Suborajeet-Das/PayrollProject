def print_payroll_report(payroll_list):
    print("=== Payroll Report ===")
    for name, position, total in payroll_list:
        print(f"{name} - {position}: ₹{total}")
