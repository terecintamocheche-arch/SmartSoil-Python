
from models.crop import Crop
from models.soil_type import SoilType
from models.threshold import Threshold


class SmartSoilService:

    def __init__(self, data_manager):
        self.data_manager = data_manager
        self.crops = {}
        self.soil_types = {}
        self.thresholds = []

    def load_thresholds(self):
        records = self.data_manager.load_threshold_records()

        # Start with empty collections
        self.crops = {}
        self.soil_types = {}
        self.thresholds = []

        for index, record in enumerate(records, start=1):

            crop_name = record["crop"]
            soil_name = record["soilType"]

            # Create a crop if it does not already exist
            if crop_name not in self.crops:
                crop_id = len(self.crops) + 1
                self.crops[crop_name] = Crop(crop_id, crop_name)

            # Create a soil type if it does not already exist
            if soil_name not in self.soil_types:
                soil_id = len(self.soil_types) + 1
                self.soil_types[soil_name] = SoilType(soil_id, soil_name)

            # Get the existing crop and soil type
            crop = self.crops[crop_name]
            soil_type = self.soil_types[soil_name]

            # Connect them using a Threshold object
            threshold = Threshold(
                index,
                crop,
                soil_type,
                record["fieldCapacity"],
                record["wiltingPoint"],
                record["managementAllowableDepletion"],
                record["threshold"]
            )

            self.thresholds.append(threshold)

        return self.thresholds
