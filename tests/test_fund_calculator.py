from unittest import TestCase

from aperture import Aperture
from assignment import Assignment
from bill_calculator import BillCalculator
from exceptions import WrongZoneTypeException
from fund_calculator import FundCalculator
from worker import Worker
from zone import Zone


class TestFundCalculator(TestCase):
    @classmethod
    def get_bill_calculator(cls):
        return BillCalculator({
            "Wall": 15.0,
            "Floor": 10.0,
            "Ceiling": 12.0,
        })

    def test_no_assignments_should_calculate_zero_balance(self):
        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance([])

        self.assertEqual(balance, 0.0)

    def test_wrong_zone_type_should_throw_exception(self):
        worker = Worker(daily_rate=250, amount_per_day=30)
        zone = Zone(type_="Other", height=5.0, width=5.0)
        assignment = Assignment(worker=worker, zones=[zone], vendor_bonus=50)

        fund_calculator = FundCalculator(self.get_bill_calculator())
        self.assertRaises(
            WrongZoneTypeException,
            lambda: fund_calculator.get_fund_balance([assignment])
        )

    def test_one_worker_one_wall_assignment_should_calculate_balance(self):
        worker = Worker(daily_rate=250, amount_per_day=30)
        zone = Zone(type_="Wall", height=5.0, width=5.0)
        assignment = Assignment(worker=worker, zones=[zone], vendor_bonus=50)

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance([assignment])

        self.assertEqual(balance, 250)

    def test_one_worker_one_wall_assignment_big_vendor_bonus_should_calculate_balance(self):
        worker = Worker(daily_rate=250, amount_per_day=30)
        zone = Zone(type_="Wall", height=5.0, width=5.0)
        assignment = Assignment(worker=worker, zones=[zone], vendor_bonus=100)

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance([assignment])

        self.assertEqual(balance, 175)

    def test_one_worker_one_big_wall_with_aperture_assignment_should_calculate_balance(self):
        worker = Worker(daily_rate=250, amount_per_day=30)
        zone = Zone(
            type_="Wall",
            height=10,
            width=10,
            apertures=[
                Aperture(height=9.0, width=5.0),
                Aperture(height=9.0, width=4.0),
            ]
        )
        assignment = Assignment(worker=worker, zones=[zone], vendor_bonus=50)

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance([assignment])

        self.assertEqual(balance, 100)

    def test_one_worker_one_floor_assignment_should_calculate_balance(self):
        worker = Worker(daily_rate=180, amount_per_day=30)
        zone = Zone(type_="Floor", height=5, width=5)
        assignment = Assignment(worker=worker, zones=[zone], vendor_bonus=50)

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance([assignment])

        self.assertEqual(balance, 209)

    def test_one_worker_one_ceiling_assignment_should_calculate_balance(self):
        worker = Worker(daily_rate=200, amount_per_day=30)
        zone = Zone(type_="Ceiling", height=5, width=5)
        assignment = Assignment(worker=worker, zones=[zone], vendor_bonus=50)

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance([assignment])

        self.assertEqual(balance, 235)

    def test_one_worker_one_small_ceiling_assignment_should_calculate_balance(self):
        worker = Worker(daily_rate=200, amount_per_day=30)
        zone = Zone(type_="Ceiling", height=3, width=5)
        assignment = Assignment(worker=worker, zones=[zone], vendor_bonus=50)

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance([assignment])

        self.assertEqual(balance, 15)

    def test_one_worker_two_ceiling_assignment_should_calculate_balance(self):
        worker = Worker(daily_rate=200, amount_per_day=30)
        zones = [
            Zone(type_="Ceiling", height=2, width=5),
            Zone(type_="Ceiling", height=3, width=5),
        ]
        assignment = Assignment(worker=worker, zones=zones, vendor_bonus=50)

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance([assignment])

        self.assertEqual(balance, 235)

    def test_one_junior_worker_one_ceiling_assignment_should_calculate_balance(self):
        worker = Worker(daily_rate=200, amount_per_day=30, is_junior=True)
        zone = Zone(type_="Ceiling", height=5, width=5)
        assignment = Assignment(worker=worker, zones=[zone], vendor_bonus=50)

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance([assignment])

        self.assertEqual(balance, 300)

    def test_one_junior_worker_one_ceiling_assignment_big_vendor_bonus_should_calculate_balance(self):
        worker = Worker(daily_rate=200, amount_per_day=30, is_junior=True)
        zone = Zone(type_="Ceiling", height=5, width=5)
        assignment = Assignment(worker=worker, zones=[zone], vendor_bonus=100)

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance([assignment])

        self.assertEqual(balance, 250)

    def test_one_junior_cheap_worker_one_ceiling_assignment_should_calculate_balance(self):
        worker = Worker(daily_rate=100, amount_per_day=30, is_junior=True)
        zone = Zone(type_="Ceiling", height=5, width=5)
        assignment = Assignment(worker=worker, zones=[zone], vendor_bonus=50)

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance([assignment])

        self.assertEqual(balance, 400)

    def test_one_senior_cheap_worker_one_ceiling_assignment_should_calculate_balance(self):
        worker = Worker(daily_rate=180, amount_per_day=30, is_junior=False)
        zone = Zone(type_="Ceiling", height=5, width=5)
        assignment = Assignment(worker=worker, zones=[zone], vendor_bonus=50)

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance([assignment])

        self.assertEqual(balance, 259)

    def test_one_worker_one_wall_assignment_two_days_less_than_max_per_day(self):
        worker = Worker(daily_rate=250, amount_per_day=30)
        zone = Zone(type_="Wall", height=9, width=5)
        assignment = Assignment(worker=worker, zones=[zone], vendor_bonus=50)

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance([assignment])

        self.assertEqual(balance, 450)

    def test_one_worker_one_wall_assignment_two_days_more_than_max_per_day(self):
        worker = Worker(daily_rate=250, amount_per_day=30)
        zone = Zone(type_="Wall", height=11, width=5)
        assignment = Assignment(worker=worker, zones=[zone], vendor_bonus=50)

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance([assignment])

        self.assertEqual(balance, 782.5)

    def test_one_worker_one_wall_assignment_one_day_more_than_max_per_day(self):
        worker = Worker(daily_rate=250, amount_per_day=60)
        zone = Zone(type_="Wall", height=11, width=5)
        assignment = Assignment(worker=worker, zones=[zone], vendor_bonus=50)

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance([assignment])

        self.assertEqual(balance, 1082.5)

    def test_two_workers_one_wall_assignment_should_calculate_balance(self):
        assignments = [
            Assignment(
                worker=Worker(daily_rate=250, amount_per_day=30),
                zones=[Zone(type_="Wall", height=5, width=5)],
                vendor_bonus=50,
            ),
            Assignment(
                worker=Worker(daily_rate=250, amount_per_day=30),
                zones=[Zone(type_="Wall", height=5, width=5)],
                vendor_bonus=50,
            ),
        ]

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance(assignments)

        self.assertEqual(balance, 500)

    def test_complex_case_should_calculate_balance(self):
        assignments = [
            Assignment(
                worker=Worker(daily_rate=250, amount_per_day=40),
                zones=[
                    Zone(type_="Floor", height=5, width=3),
                    Zone(type_="Wall", height=10, width=10),
                ],
                vendor_bonus=100,
            )
        ]

        worker = Worker(daily_rate=200, amount_per_day=30, is_junior=True)
        assignments.extend(
            [
                Assignment(
                    worker=worker,
                    zones=[
                        Zone(type_="Ceiling", height=5, width=5),
                        Zone(
                            type_="Wall",
                            height=10,
                            width=10,
                            apertures=[
                                Aperture(height=9.0, width=5.0),
                                Aperture(height=9.0, width=4.0),
                            ],
                        )
                    ],
                    vendor_bonus=50,
                ),
                Assignment(
                    worker=worker,
                    zones=[
                        Zone(type_="Ceiling", height=5, width=5),
                        Zone(
                            type_="Wall",
                            height=10,
                            width=10,
                            apertures=[
                                Aperture(height=9.0, width=5.0),
                                Aperture(height=9.0, width=4.0),
                            ],
                        )
                    ],
                    vendor_bonus=50,
                ),
            ]
        )

        assignments.append(
            Assignment(
                worker=Worker(daily_rate=280, amount_per_day=60),
                zones=[
                    Zone(type_="Wall", height=1, width=5),
                    Zone(type_="Wall", height=11, width=5),
                ],
                vendor_bonus=50,
            ),
        )

        fund_calculator = FundCalculator(self.get_bill_calculator())
        balance = fund_calculator.get_fund_balance(assignments)

        self.assertEqual(balance, 4221.5)
