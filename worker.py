class Worker:
    def __init__(
        self,
        daily_rate: float,
        amount_per_day: float,
        is_junior: bool = False
    ):
        self.daily_rate = daily_rate
        self.amount_per_day = amount_per_day
        self.is_junior = is_junior
