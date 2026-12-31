# packages: folium
# task: interactive map with markers
import folium
from folium.plugins import HeatMap, MarkerCluster

cities = [
    ("Paris", 48.8566, 2.3522, 2.1),
    ("London", 51.5074, -0.1278, 8.9),
    ("Berlin", 52.52, 13.405, 3.6),
    ("Madrid", 40.4168, -3.7038, 3.3),
]

m = folium.Map(location=[48.0, 5.0], zoom_start=5, tiles="OpenStreetMap")
cluster = MarkerCluster(name="Cities").add_to(m)
for name, lat, lon, pop in cities:
    folium.Marker(
        [lat, lon],
        popup=folium.Popup(f"<b>{name}</b><br>{pop}M", max_width=200),
        tooltip=name,
        icon=folium.Icon(color="red" if pop > 5 else "blue", icon="info-sign"),
    ).add_to(cluster)
    folium.CircleMarker([lat, lon], radius=pop * 2, fill=True, fill_opacity=0.4).add_to(m)

folium.PolyLine([[c[1], c[2]] for c in cities], color="green", weight=2).add_to(m)
HeatMap([[c[1], c[2], c[3]] for c in cities], name="Heat", show=False).add_to(m)

area = {"type": "Feature", "properties": {"name": "zone"},
        "geometry": {"type": "Polygon", "coordinates": [[[0, 46], [8, 46], [8, 50], [0, 50], [0, 46]]]}}
folium.GeoJson(area, name="Zone", tooltip=folium.GeoJsonTooltip(fields=["name"])).add_to(m)
folium.LayerControl().add_to(m)
m.fit_bounds([[40, -4], [53, 14]])
m.save("map.html")
print("saved map.html", len(m.get_root().render()), "chars")
