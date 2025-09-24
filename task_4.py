class EmployeeSalary:
    hourly_payment = 400
    
    def __init__(self, name, hours=None, rest_days=None, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email
    
    @classmethod
    def get_hours(cls, name, hours=None, rest_days=None, email=None):
        if hours is None:
            if rest_days is None:
                rest_days = 2
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def get_email(cls, name, hours=None, rest_days=None, email=None):
        if email is None:
            email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def set_hourly_payment(cls, new_payment):
        cls.hourly_payment = new_payment
    
    def salary(self):
        return self.hours * self.hourly_payment
    
emp1 = EmployeeSalary("Александер", hours=40, rest_days=2, email="alex@company.com")
print(f"Зарплата {emp1.name}: {emp1.salary()}")

emp2 = EmployeeSalary.get_hours("Семён", rest_days=3)
print(f"Зарплата {emp2.name}: {emp2.salary()}")

emp3 = EmployeeSalary.get_email("Елена", hours=35)
print(f"Email {emp3.name}: {emp3.email}")

EmployeeSalary.set_hourly_payment(450)
print(f"Новая зарплата {emp1.name}: {emp1.salary()}")