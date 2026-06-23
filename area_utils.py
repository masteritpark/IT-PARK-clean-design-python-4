from aperture import Aperture
from zone import Zone


def get_area(zone: Zone) -> float:
    return zone.area()


def get_aperture_area(aperture: Aperture):
    return aperture.area()