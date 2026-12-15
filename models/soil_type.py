
class SoilType:
    def __init__(self, soil_name):
        self.soil_name = soil_name
        self._thresholds = []

    @property
    def soil_name(self):
        return self._soil_name

    @soil_name.setter
    def soil_name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Soil name cannot be empty.")

        self._soil_name = value.strip().lower()

    @property
    def thresholds(self):
        return self._thresholds

    def add_threshold(self, threshold):
        if threshold not in self._thresholds:
            self._thresholds.append(threshold)

    def __str__(self):
        return self.soil_name
