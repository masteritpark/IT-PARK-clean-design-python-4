from typing import List, Optional

from aperture import Aperture


class Zone:
    def __init__(
        self,
        type_: str,
        height: float,
        width: float,
        apertures: Optional[List[Aperture]] = None
    ):
        self.type = type_
        self.height = height
        self.width = width
        self.apertures = apertures or []

    def area(self) -> float:
        apertures_area = sum(aperture.area() for aperture in self.apertures)
        return self.height * self.width - apertures_area