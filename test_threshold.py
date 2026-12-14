from models.crop import Crop
from models.soil_type import SoilType
from models.threshold import Threshold

maize = Crop(1, "Maize")
sand = SoilType(1, "Sand")

threshold = Threshold(
    1,
    maize,
    sand,
    12,
    4,
    50,
    8
)

print(threshold)
print(maize.thresholds)
print(sand.thresholds)