
class Crop:
    def __init__(self, crop_id, crop_name):
        self._crop_id = crop_id
        self._crop_name = crop_name
        self._thresholds = []

    @property
    def crop_id(self):
        return self._crop_id

    @property
    def crop_name(self):
        return self._crop_name

    @crop_name.setter
    def crop_name(self, value):
        if not value.strip():
            raise ValueError("Crop name cannot be empty.")
        self._crop_name = value

    @property
    def thresholds(self):
        return self._thresholds

    def add_threshold(self, threshold):
        self._thresholds.append(threshold)

    def __str__(self):
        return self.crop_name
