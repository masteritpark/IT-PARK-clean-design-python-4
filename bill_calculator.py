from typing import Dict

from area_utils import get_area
from exceptions import WrongZoneTypeException
from zone import Zone


class BillCalculator:
    MATERIAL_AREA_FACTOR = 10
    ONE_DAY_MAX_AREA = 50
    MULTI_DAY_PRICE_FACTOR = 1.1

    def __init__(self, zone_type_work_price: Dict[str, float]):
        self._zone_type_work_price = zone_type_work_price

    def _validate_zone(self, zone: Zone):
        if zone.type not in self._zone_type_work_price:
            raise WrongZoneTypeException(f"Zone type {zone.type!r} not found")

    def _get_material_price(self, area: float) -> float:
        return self.MATERIAL_AREA_FACTOR * area

    def _get_work_price(self, area: float, type_: str) -> float:
        price = area * self._zone_type_work_price[type_]
        if area < self.ONE_DAY_MAX_AREA:
            return price
        return price * self.MULTI_DAY_PRICE_FACTOR

    def _get_zone_bill_price(self, zone: Zone) -> float:
        area = get_area(zone)

        material_price = self._get_material_price(area)
        work_price = self._get_work_price(area, zone.type)

        return material_price + work_price

    def calculate_zone_bill_price(self, zone: Zone) -> float:
        self._validate_zone(zone)
        return self._get_zone_bill_price(zone)
