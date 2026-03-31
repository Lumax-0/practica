from employee import Employee
from salary import SalaryCalculation
from bank import BankDetails
from address import Address

salary = SalaryCalculation(
    base_salary=1000,
    overtime_hours=10,
    tax_rate=0.2,
    pension_rate=0.05,
    health_rate=0.03
)

bank = BankDetails("Kaspi", "123456", "KZ001")
address = Address("Street 1", "Almaty", "050000", "Kazakhstan")

emp = Employee("Max", "IT", salary, bank, address)

emp.send_payslip()