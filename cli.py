
from services.data_manager import DataManager
from services.smartsoil_service import SmartSoilService
from services.recommendation_service import RecommendationService


def get_moisture():
    while True:
        try:
            moisture = float(input("Enter soil moisture percentage: "))

            if 0 <= moisture <= 100:
                return moisture

            print("Moisture must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


def get_date():
    while True:
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            from models.measurement import Measurement
            Measurement(date)
            return date
        except ValueError as error:
            print(error)


def show_readings(smartsoil):
    readings = smartsoil.farm.soil_readings

    if not readings:
        print("No soil readings found.")
        return

    for index, reading in enumerate(readings, start=1):
        print(f"{index}. {reading}")


def run_cli():
    data_manager = DataManager()
    smartsoil = SmartSoilService(data_manager)

    smartsoil.load_thresholds()
    smartsoil.load_soil_readings()

    recommendation_service = RecommendationService(smartsoil)

    print("\nWelcome to SmartSoil")
    print("Farm:", smartsoil.farm.farm_name)

    while True:
        print("\n===== SMARTSOIL MENU =====")
        print("1. Add soil reading")
        print("2. View soil readings")
        print("3. Update soil reading")
        print("4. Delete soil reading")
        print("5. Get irrigation recommendation")
        print("6. View available crops")
        print("7. View available soil types")
        print("8. Exit")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                date = get_date()
                moisture = get_moisture()

                reading = smartsoil.add_soil_reading(moisture, date)

                print("Reading saved successfully.")
                print(reading)

            elif choice == "2":
                show_readings(smartsoil)

            elif choice == "3":
                show_readings(smartsoil)

                readings = smartsoil.farm.soil_readings

                if readings:
                    position = int(input("Enter reading number to update: ")) - 1

                    if 0 <= position < len(readings):
                        date = get_date()
                        moisture = get_moisture()

                        smartsoil.update_soil_reading(
                            position, moisture, date
                        )

                        print("Reading updated successfully.")
                    else:
                        print("Invalid reading number.")

            elif choice == "4":
                show_readings(smartsoil)

                readings = smartsoil.farm.soil_readings

                if readings:
                    position = int(input("Enter reading number to delete: ")) - 1

                    if 0 <= position < len(readings):
                        smartsoil.delete_soil_reading(position)
                        print("Reading deleted successfully.")
                    else:
                        print("Invalid reading number.")

            elif choice == "5":
                print("\nAvailable crops:")
                print(", ".join(smartsoil.crops.keys()))

                crop = input("Enter crop name: ").strip().lower()

                print("\nAvailable soil types:")
                print(", ".join(smartsoil.soil_types.keys()))

                soil = input("Enter soil type: ").strip().lower()

                moisture = get_moisture()

                recommendation = recommendation_service.get_recommendation(
                    crop, soil, moisture
                )

                print("\nRecommendation:")
                print(recommendation)

            elif choice == "6":
                print("\nAvailable crops:")

                for crop in smartsoil.crops.values():
                    print(crop.crop_name)

            elif choice == "7":
                print("\nAvailable soil types:")

                for soil in smartsoil.soil_types.values():
                    print(soil.soil_name)

            elif choice == "8":
                print("Thank you for using SmartSoil.")
                break

            else:
                print("Invalid choice. Please select 1 to 8.")

        except ValueError as error:
            print("Error:", error)

        except (IndexError, TypeError):
            print("Please enter a valid selection.")
