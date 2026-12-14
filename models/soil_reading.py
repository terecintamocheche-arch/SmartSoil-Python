
from models.measurement import Measurement


class SoilReading(Measurement):
    def __init__(self, measurement_id, date_recorded, moisture_level):
        super().__init__(measurement_id, date_recorded)
        self._moisture_level = moisture_level

    @property
    def moisture_level(self):
        return self._moisture_level

    @moisture_level.setter
    def moisture_level(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Moisture level must be a number.")

        if value < 0 or value > 100:
            raise ValueError("Moisture level must be between 0 and 100.")

        self._moisture_level = value

    def __str__(self):
        return (
            f"Soil Reading {self.measurement_id}: "
            f"{self.moisture_level}% moisture "
            f"recorded on {self.date_recorded}"
        )
