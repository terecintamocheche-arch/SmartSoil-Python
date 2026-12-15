
class RecommendationService:

    def __init__(self, smartsoil_service):
        self.smartsoil_service = smartsoil_service

    def get_recommendation(self, crop_name, soil_name, moisture_level):

        # Check whether the crop exists
        if crop_name not in self.smartsoil_service.crops:
            raise ValueError("Crop not found.")

        # Check whether the soil type exists
        if soil_name not in self.smartsoil_service.soil_types:
            raise ValueError("Soil type not found.")

        # Find the correct crop-soil threshold
        crop = self.smartsoil_service.crops[crop_name]

        for threshold in crop.thresholds:
            if threshold.soil_type.soil_name == soil_name:

                required_moisture = threshold.threshold

                if moisture_level < required_moisture:
                    return (
                        f"Moisture is below the threshold. "
                        f"Consider irrigation. "
                        f"Required threshold: {required_moisture}%."
                    )

                return (
                    f"Soil moisture is at or above the threshold. "
                    f"No irrigation trigger based on this reading. "
                    f"Threshold: {required_moisture}%."
                )

        raise ValueError("No threshold found for this crop and soil combination.")
