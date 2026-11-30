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

def clear_map(img):
    scl = img.select("SCL")
    clear = scl.neq(3).And(scl.neq(8)).And(scl.neq(9)).And(scl.neq(10))    # 1 = clear, 0 = cloud or shadow

    return clear
def add_ndvi(img):
    return img.normalizedDifference(["B8", "B4"]).rename("NDVI")

# --- One district, one year -> mean July NDVI on cropland + number of days + clear pixel counts ---
def july_ndvi(gb_name, year):
    district = gb_districts.filter(ee.Filter.eq("shapeName", gb_name)).first().geometry()
    images = (ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
              .filterBounds(district)
              .filterDate(f"{year}-07-01", f"{year}-08-01"))
    ndvi = images.map(mask_clouds).map(add_ndvi).median()
    ndvi_crop = ndvi.updateMask(cropland)
    mean = ndvi_crop.reduceRegion(reducer=ee.Reducer.mean(), geometry=district, scale=10, maxPixels=1e9)
    clear_count = (images.map(clear_map).sum())
    mean_clear = clear_count.updateMask(cropland).reduceRegion(reducer=ee.Reducer.mean(), geometry=district, scale=30, maxPixels=1e9)
    no_clear = clear_count.eq(0).updateMask(cropland).reduceRegion(reducer=ee.Reducer.mean(), geometry=district, scale=30, maxPixels=1e9)
    timestamps = images.aggregate_array("system:time_start")
    return mean.getInfo()["NDVI"], timestamps.map(lambda x: ee.Date(x).format("YYYY-MM-dd")).distinct().size().getInfo(), mean_clear.getInfo()["SCL"], no_clear.getInfo()["SCL"]
mapping = pd.read_csv("data/district_mapping.csv")
study_districts = mapping[mapping["province"].isin(["Kırklareli", "Tekirdağ"])]
rows = []
for _, row in study_districts.iterrows():
    for year in range(2017, 2026):
        ndvi, n_days, mean_clear, no_clear = july_ndvi(row["gb_name"], year)
        rows.append({"code": row["code"], "year": year, "ndvi_july": ndvi, "n_days_july": n_days, "province": row["province"], "district": row["district"], "mean_clear": mean_clear, "no_clear": no_clear})
        print(row["district"], year, ndvi, n_days, mean_clear, no_clear)
ndvi_table = pd.DataFrame(rows)
ndvi_table.to_csv("data/processed/ndvi_july.csv", index=False)
print(ndvi_table.shape)
