'''Build a program that accepts employee ID, name and salary using sys.argv.
Convert the appropriate values, calculate annual salary assuming the input salary is monthly, and print a clean employee report.
Also handle missing arguments without an IndexError.
python employee.py 1001 Rahul 50000'''
import sys
if len(sys.argv)<4:
    print("your missing arguments!!!!")
    sys.exit()
employee_id = int(sys.argv[1])
name = sys.argv[2]
salary = int(sys.argv[3])
annual = salary * 12
print("-"*35)
print("         EMPLOYEE REPORT")
print("-"*35)
print(f"EMPLOYEE ID : {employee_id}")
print(f"EMPLOYEE NAME : {name}")
print(f"EMPLOYEE MONTHLY SALARY : {salary:,.2f}")
print(f"EMPLOYEE ANNUAL SALARY : {annual:,.2f}")
print("-"*35)