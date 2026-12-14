from models.soil_reading import SoilReading

reading = SoilReading(1, "2026-12-14", 35.5)

print(reading.measurement_id)
print(reading.date_recorded)
print(reading.moisture_level)
print(reading)
