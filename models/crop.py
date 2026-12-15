
class Crop:
    def __init__(self, crop_name):
        self.crop_name = crop_name
        self._thresholds = []

    @property
    def crop_name(self):
        return self._crop_name

    @crop_name.setter
    def crop_name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Crop name cannot be empty.")

        self._crop_name = value.strip().lower()

    @property
    def thresholds(self):
        return self._thresholds

    def add_threshold(self, threshold):
        if threshold not in self._thresholds:
            self._thresholds.append(threshold)

    def __str__(self):
        return self.crop_name
