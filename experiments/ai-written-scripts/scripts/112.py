# packages: geopandas shapely pyproj
# task: spatial analysis with GeoPandas
import geopandas as gpd
from shapely.geometry import Point, box

cities = gpd.GeoDataFrame(
    {"name": ["Paris", "Lyon", "Berlin"], "pop": [2.1, 0.5, 3.6]},
    geometry=[Point(2.35, 48.86), Point(4.84, 45.76), Point(13.4, 52.52)],
    crs="EPSG:4326",
)
regions = gpd.GeoDataFrame(
    {"region": ["west", "east"]},
    geometry=[box(-5, 42, 8, 51), box(8, 45, 16, 55)],
    crs="EPSG:4326",
)

joined = gpd.sjoin(cities, regions, how="left", predicate="within")
print(joined[["name", "region"]])

metric = cities.to_crs(epsg=3035)
paris = metric.loc[metric["name"] == "Paris", "geometry"].iloc[0]
metric["dist_km"] = metric.distance(paris) / 1000
print(metric[["name", "dist_km"]].round(1))

buffers = metric.copy()
buffers["geometry"] = metric.buffer(100_000)
print(buffers.area.div(1e6).round(0))

dissolved = regions.assign(k=1).dissolve(by="k")
print(dissolved.total_bounds, dissolved.union_all().geom_type)

cities.to_file("cities.geojson", driver="GeoJSON")
loaded = gpd.read_file("cities.geojson")
print(loaded.crs, len(loaded))
print(joined.groupby("region")["pop"].sum())
