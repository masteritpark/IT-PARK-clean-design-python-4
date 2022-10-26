from typing import List

from area_utils import get_area
from assignment import Assignment
from bill_calculator import BillCalculator
from salary_calculator import SalaryCalculator


class FundCalculator:
    SENIOR_BONUS_FACTOR = 1.5

    def __init__(self, bill_calculator: BillCalculator):
        self._bill_calculator = bill_calculator

    @classmethod
    def _get_assignment_bonus(cls, assignment: Assignment) -> float:
        if assignment.worker.is_junior:
            return assignment.vendor_bonus

        return assignment.vendor_bonus * cls.SENIOR_BONUS_FACTOR

    def get_fund_balance(self, assignments: List[Assignment]) -> float:
        salaries = 0.0
        bill = 0.0

        for assignment in assignments:
            total_area = sum(map(get_area, assignment.zones))
            salaries += (
                SalaryCalculator.calculate_salary(
                    assignment.worker, total_area
                )
                + self._get_assignment_bonus(assignment)
            )
            bill += sum(
                map(
                    self._bill_calculator.calculate_zone_bill_price,
                    assignment.zones
                )
            )

        return bill - salaries
