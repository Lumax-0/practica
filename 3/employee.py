from services import PostalService, BankService, Logger


class Employee:
    def __init__(self, name, department, salary, bank_details, address):
        self.name = name
        self.department = department
        self.salary = salary
        self.bank_details = bank_details
        self.address = address

    def send_payslip(self):
        net = self.salary.calculate_net_salary()

        PostalService.send(self.address.format(), f"Payslip: {net}")
        BankService.transfer(self.bank_details, net)

        Logger.log(f"{self.name} paid {net} to {self.bank_details}")