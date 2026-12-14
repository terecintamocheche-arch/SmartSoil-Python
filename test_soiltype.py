from models.soil_type import SoilType

sand = SoilType(1, "Sand")
loam = SoilType(2, "Loam")

print(sand.soil_name)
print(loam.soil_name)