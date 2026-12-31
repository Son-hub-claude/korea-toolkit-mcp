# packages: shapely
# task: geometry operations on polygons
from shapely import STRtree, wkt
from shapely.geometry import LineString, Point, Polygon, box, mapping, shape
from shapely.ops import nearest_points, unary_union

square = Polygon([(0, 0), (4, 0), (4, 4), (0, 4)])
other = box(2, 2, 6, 6)
circle = Point(5, 1).buffer(1.5)

print("area:", square.area, "perimeter:", square.length)
print("intersection:", square.intersection(other).area)
print("union:", unary_union([square, other, circle]).area)
print("difference:", square.difference(other).wkt)
print("contains point:", square.contains(Point(1, 1)))
print("intersects circle:", square.intersects(circle))
print("centroid:", square.centroid)

road = LineString([(-1, 2), (7, 3)])
print("road inside square:", road.intersection(square).length)
print("midpoint:", road.interpolate(0.5, normalized=True))

p1, p2 = nearest_points(square, Point(10, 10))
print("nearest:", p1, p2, p1.distance(p2))

points = [Point(x, y) for x in range(10) for y in range(10)]
tree = STRtree(points)
inside = tree.query(square, predicate="contains")
print("points inside:", len(inside))
print("nearest index:", tree.nearest(Point(3.2, 7.8)))

geojson = mapping(square)
print(geojson["type"], shape(geojson).equals(square))
print(wkt.loads("POLYGON ((0 0, 1 1, 1 0, 0 1, 0 0))").is_valid)
print(road.simplify(0.5).bounds, square.convex_hull)
