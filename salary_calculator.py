from worker import Worker


class SalaryCalculator:

    @classmethod
    def calculate_salary(cls, worker: Worker, area: float) -> float:
        return worker.calculate_salary(area)