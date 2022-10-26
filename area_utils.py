from aperture import Aperture
from zone import Zone


def get_area(zone: Zone) -> float:
    total_apertures_area = sum(map(get_aperture_area, zone.apertures))
    return zone.height * zone.width - total_apertures_area


def get_aperture_area(aperture: Aperture):
    return aperture.height * aperture.width
