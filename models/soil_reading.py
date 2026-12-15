
from models.measurement import Measurement


class SoilReading(Measurement):
    def __init__(self, date_recorded, moisture_level, farm):
        super().__init__(date_recorded)
        self.moisture_level = moisture_level
        self._farm = farm

    @property
    def moisture_level(self):
        return self._moisture_level

    @moisture_level.setter
    def moisture_level(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Moisture level must be a number.")

        if not 0 <= value <= 100:
            raise ValueError("Moisture must be between 0 and 100.")

        self._moisture_level = value

    @property
    def farm(self):
        return self._farm

    def __str__(self):
        return (
            f"Date: {self.date_recorded} | "
            f"Moisture: {self.moisture_level}% | "
            f"Farm: {self.farm.farm_name}"
        )
