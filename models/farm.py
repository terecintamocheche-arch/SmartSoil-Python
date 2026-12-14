
class Farm:
    def __init__(self):
        self._farm_id = 1
        self._farm_name = "Galana-Kulalu"
        self._location = "Kenya"
        self._soil_readings = []

    @property
    def farm_id(self):
        return self._farm_id

    @property
    def farm_name(self):
        return self._farm_name

    @property
    def location(self):
        return self._location

    @property
    def soil_readings(self):
        return self._soil_readings

    def add_soil_reading(self, reading):
        if reading not in self._soil_readings:
            self._soil_readings.append(reading)

    def __str__(self):
        return f"{self.farm_name} - {self.location}"
