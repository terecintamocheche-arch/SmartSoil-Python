
class SoilType:
    def __init__(self, soil_type_id, soil_name):
        self._soil_type_id = soil_type_id
        self._soil_name = soil_name
        self._thresholds = []

    @property
    def soil_type_id(self):
        return self._soil_type_id

    @property
    def soil_name(self):
        return self._soil_name

    @soil_name.setter
    def soil_name(self, value):
        if not value.strip():
            raise ValueError("Soil name cannot be empty.")
        self._soil_name = value

    @property
    def thresholds(self):
        return self._thresholds

    def add_threshold(self, threshold):
        self._thresholds.append(threshold)

    def __str__(self):
        return self.soil_name
