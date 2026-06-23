import math


class Worker:
    SENIOR_SALARY_FACTOR = 1.2

    def __init__(
        self,
        daily_rate: float,
        amount_per_day: float,
        is_junior: bool = False
    ):
        self.daily_rate = daily_rate
        self.amount_per_day = amount_per_day
        self.is_junior = is_junior

    def calculate_salary(self, area: float) -> float:
        days = math.ceil(area / self.amount_per_day)
        base_salary = self.daily_rate * days

        if self.is_junior:
            return base_salary

        return base_salary * self.SENIOR_SALARY_FACTOR