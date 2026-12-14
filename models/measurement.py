
class Measurement:
    def __init__(self, measurement_id, date_recorded):
        self._measurement_id = measurement_id
        self._date_recorded = date_recorded

    @property
    def measurement_id(self):
        return self._measurement_id

    @property
    def date_recorded(self):
        return self._date_recorded

    def __str__(self):
        return f"Measurement {self.measurement_id} recorded on {self.date_recorded}"
