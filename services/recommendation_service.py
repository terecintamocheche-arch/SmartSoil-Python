
class RecommendationService:

    def __init__(self, smartsoil_service):
        self.smartsoil_service = smartsoil_service

    def get_recommendation(self, crop_name, soil_name, moisture_level):

        if not isinstance(moisture_level, (int, float)) or isinstance(moisture_level, bool):
            raise ValueError("Moisture must be a number.")

        if not 0 <= moisture_level <= 100:
            raise ValueError("Moisture must be between 0 and 100.")

        crop_name = crop_name.strip().lower()
        soil_name = soil_name.strip().lower()

        if crop_name not in self.smartsoil_service.crops:
            raise ValueError("Crop not found.")

        crop = self.smartsoil_service.crops[crop_name]

        for threshold in crop.thresholds:

            if threshold.soil_type.soil_name == soil_name:

                if moisture_level < threshold.threshold:
                    return (
                        "Moisture is below the threshold. "
                        "Consider irrigation. "
                        f"Threshold: {threshold.threshold}%."
                    )

                return (
                    "Moisture is at or above the threshold. "
                    "No irrigation trigger based on this reading. "
                    f"Threshold: {threshold.threshold}%."
                )

        raise ValueError("No threshold found for this crop and soil combination.")
