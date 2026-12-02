import ee
import pandas as pd

ee.Initialize(project="werim-514813")
point = ee.Geometry.Point([27.51, 40.98])
collection = ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
image = collection.filterBounds(point).filterDate("2025-07-01", "2025-07-31").first()
print(ee.Date(image.get('system:time_start')).format("YYYY-MM-dd").getInfo())
yeni = pd.read_csv("data/processed/ndvi_july.csv")
eski = pd.read_csv("data/processed/ndvi_tekirdag.csv")
birlesik = yeni.merge(eski, on=["code", "year"])
fark = birlesik["ndvi_july_x"] - birlesik["ndvi_july_y"]
print(fark.abs().max())
