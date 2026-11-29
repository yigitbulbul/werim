import ee
import pandas as pd
ee.Initialize(project="werim-514813")

# --- Things that are the same for every district and year ---
gb_districts = ee.FeatureCollection("WM/geoLab/geoBoundaries/600/ADM2").filter(ee.Filter.eq("shapeGroup", "TUR"))
cropland = ee.ImageCollection("ESA/WorldCover/v200").first().select("Map").eq(40)

def mask_clouds(img):
    scl = img.select("SCL")
    clear = scl.neq(3).And(scl.neq(8)).And(scl.neq(9)).And(scl.neq(10))    # drop cloud shadow and clouds
    return img.updateMask(clear)

def add_ndvi(img):
    return img.normalizedDifference(["B8", "B4"]).rename("NDVI")

# --- One district, one year -> mean July NDVI on cropland + number of images ---
def july_ndvi(gb_name, year):
    district = gb_districts.filter(ee.Filter.eq("shapeName", gb_name)).first().geometry()
    images = (ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
              .filterBounds(district)
              .filterDate(f"{year}-07-01", f"{year}-08-01"))
    ndvi = images.map(mask_clouds).map(add_ndvi).median()
    ndvi_crop = ndvi.updateMask(cropland)
    mean = ndvi_crop.reduceRegion(reducer=ee.Reducer.mean(), geometry=district, scale=10, maxPixels=1e9)
    return mean.getInfo()["NDVI"], images.size().getInfo()
mapping = pd.read_csv("data/district_mapping.csv")
tekirdag = mapping[mapping["province"] == "Tekirdağ"]
rows = []
for _, row in tekirdag.iterrows():
    for year in range(2017, 2026):
        ndvi, n_images = july_ndvi(row["gb_name"], year)
        rows.append({"code": row["code"], "year": year, "ndvi_july": ndvi, "n_images_july": n_images, "province": row["province"], "district": row["district"]})
        print(row["district"], year, ndvi, n_images)
ndvi_table = pd.DataFrame(rows)
ndvi_table.to_csv("data/processed/ndvi_tekirdag.csv", index=False)
print(ndvi_table.shape)
