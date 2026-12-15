
from models.crop import Crop
from models.soil_type import SoilType
from models.threshold import Threshold
from models.farm import Farm
from models.soil_reading import SoilReading


class SmartSoilService:

    def __init__(self, data_manager):
        self.data_manager = data_manager
        self.farm = Farm()
        self.crops = {}
        self.soil_types = {}
        self.thresholds = []

    def load_thresholds(self):
        records = self.data_manager.load_threshold_records()

        self.crops.clear()
        self.soil_types.clear()
        self.thresholds.clear()

        for record in records:
            crop_name = record["crop"].strip().lower()
            soil_name = record["soilType"].strip().lower()

            if crop_name not in self.crops:
                self.crops[crop_name] = Crop(crop_name)

            if soil_name not in self.soil_types:
                self.soil_types[soil_name] = SoilType(soil_name)

            crop = self.crops[crop_name]
            soil_type = self.soil_types[soil_name]

            threshold = Threshold(
                crop,
                soil_type,
                record["fieldCapacity"],
                record["wiltingPoint"],
                record["managementAllowableDepletion"],
                record["threshold"]
            )

            self.thresholds.append(threshold)

        return self.thresholds

    def add_soil_reading(self, moisture_level, date_recorded):
        reading = SoilReading(
            date_recorded,
            moisture_level,
            self.farm
        )

        self.farm.add_soil_reading(reading)
        self.save_soil_readings()

        return reading

    def save_soil_readings(self):
        readings = []

        for reading in self.farm.soil_readings:
            readings.append({
                "date_recorded": reading.date_recorded,
                "moisture_level": reading.moisture_level
            })

        self.data_manager.save_data("readings.json", readings)

    def load_soil_readings(self):
        records = self.data_manager.load_data("readings.json")

        self.farm.soil_readings.clear()

        if records is None:
            return []

        for record in records:
            reading = SoilReading(
                record["date_recorded"],
                record["moisture_level"],
                self.farm
            )

            self.farm.add_soil_reading(reading)

        return self.farm.soil_readings

    def update_soil_reading(self, position, moisture_level, date_recorded):
        reading = self.farm.soil_readings[position]

        reading.date_recorded = date_recorded
        reading.moisture_level = moisture_level

        self.save_soil_readings()

    def delete_soil_reading(self, position):
        del self.farm.soil_readings[position]
        self.save_soil_readings()
