class SalaryCalculation:
    def __init__(self, base_salary, overtime_hours,
                 tax_rate, pension_rate, health_rate):
        self.base_salary = base_salary
        self.overtime_hours = overtime_hours
        self.tax_rate = tax_rate
        self.pension_rate = pension_rate
        self.health_rate = health_rate

    def calculate_net_salary(self):
        gross = self.base_salary + (self.overtime_hours * self.base_salary / 160 * 1.5)

        tax = gross * self.tax_rate
        pension = gross * self.pension_rate
        health = gross * self.health_rate

        return gross - tax - pension - health