from typing import List

from worker import Worker
from zone import Zone


class Assignment:
    SENIOR_BONUS_FACTOR = 1.5

    def __init__(
        self,
        worker: Worker,
        zones: List[Zone],
        vendor_bonus: float
    ):
        self.worker = worker
        self.zones = zones
        self.vendor_bonus = vendor_bonus

    def total_area(self) -> float:
        return sum(zone.area() for zone in self.zones)

    def bonus(self) -> float:
        if self.worker.is_junior:
            return self.vendor_bonus

        return self.vendor_bonus * self.SENIOR_BONUS_FACTOR

    def salary(self) -> float:
        return self.worker.calculate_salary(self.total_area()) + self.bonus()