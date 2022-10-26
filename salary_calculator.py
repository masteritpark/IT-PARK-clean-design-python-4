import math

from worker import Worker


class SalaryCalculator:
    SENIOR_SALARY_FACTOR = 1.2

    @classmethod
    def calculate_salary(cls, worker: Worker, area: float) -> float:
        days = math.ceil(area / worker.amount_per_day)
        base_salary = worker.daily_rate * days

        if worker.is_junior:
            return base_salary
        return base_salary * cls.SENIOR_SALARY_FACTOR
