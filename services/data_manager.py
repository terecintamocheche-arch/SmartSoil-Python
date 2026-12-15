
import json
import os


class DataManager:

    def save_data(self, filename, data):
        os.makedirs("data", exist_ok=True)
        file_path = os.path.join("data", filename)

        with open(file_path, "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self, filename):
        file_path = os.path.join("data", filename)

        if not os.path.exists(file_path):
            return None

        with open(file_path, "r") as file:
            return json.load(file)

    def load_threshold_records(self):
        data = self.load_data("thresholds.json")

        if data is None:
            raise FileNotFoundError("Thresholds file was not found.")

        return data["records"]
