from typing import List

from assignment import Assignment
from bill_calculator import BillCalculator


class FundCalculator:

    def __init__(self, bill_calculator: BillCalculator):
        self._bill_calculator = bill_calculator

    def get_fund_balance(self, assignments: List[Assignment]) -> float:
        salaries = 0.0
        bill = 0.0

        for assignment in assignments:
            salaries += assignment.salary()
            bill += sum(
                self._bill_calculator.calculate_zone_bill_price(zone)
                for zone in assignment.zones
            )

        return bill - salaries