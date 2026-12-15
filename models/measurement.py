
from datetime import datetime


class Measurement:
    def __init__(self, date_recorded):
        self.date_recorded = date_recorded

    @property
    def date_recorded(self):
        return self._date_recorded

    @date_recorded.setter
    def date_recorded(self, value):
        try:
            datetime.strptime(value, "%Y-%m-%d")
        except (ValueError, TypeError):
            raise ValueError("Date must be in YYYY-MM-DD format.")

        self._date_recorded = value

    def __str__(self):
        return f"Measurement recorded on {self.date_recorded}"
