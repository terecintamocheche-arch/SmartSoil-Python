
class Threshold:
    def __init__(
        self,
        crop,
        soil_type,
        field_capacity,
        wilting_point,
        management_allowable_depletion,
        threshold
    ):
        self._crop = crop
        self._soil_type = soil_type
        self._field_capacity = field_capacity
        self._wilting_point = wilting_point
        self._management_allowable_depletion = management_allowable_depletion
        self._threshold = threshold

        crop.add_threshold(self)
        soil_type.add_threshold(self)

    @property
    def crop(self):
        return self._crop

    @property
    def soil_type(self):
        return self._soil_type

    @property
    def field_capacity(self):
        return self._field_capacity

    @property
    def wilting_point(self):
        return self._wilting_point

    @property
    def management_allowable_depletion(self):
        return self._management_allowable_depletion

    @property
    def threshold(self):
        return self._threshold

    def __str__(self):
        return f"{self.crop} - {self.soil_type}: {self.threshold}%"
