from typing import List

from worker import Worker
from zone import Zone


class Assignment:
    def __init__(
        self,
        worker: Worker,
        zones: List[Zone],
        vendor_bonus: float
    ):
        self.worker = worker
        self.zones = zones
        self.vendor_bonus = vendor_bonus
