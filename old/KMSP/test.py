import json
import ijson
from shapely.geometry import Polygon, Point

# ---- CONFIG ----
input_file = "buildings.json"
output_file = "buildings_index.json"

# Replace with your bounding polygon coordinates
polygon_coords = [
    (
        -94.3866053,
        45.5731127
    ),
    (
        -94.2018154,
        45.664209
    ),
    (
        -93.973611,
        45.5746711
    ),
    (
        -93.5639562,
        45.6229615
    ),
    (
        -93.1487354,
        45.6058309
    ),
    (
        -92.9443381,
        45.5950226
    ),
    (
        -92.797262,
        45.4340763
    ),
    (
        -92.5993923,
        45.4332192
    ),
    (
        -92.6249529,
        45.2202403
    ),
    (
        -92.4859722,
        45.1701105
    ),
    (
        -92.4864415,
        45.0850494
    ),
    (
        -92.5304461,
        44.9705074
    ),
    (
        -92.5808903,
        44.8184433
    ),
    (
        -92.8191613,
        44.6832636
    ),
    (
        -93.3260693,
        44.5277221
    ),
    (
        -93.6001612,
        44.5131024
    ),
    (
        -93.8264545,
        44.6204686
    ),
    (
        -93.8533143,
        44.877674
    ),
    (
        -93.8922834,
        44.9571355
    ),
    (
        -93.8829855,
        45.0733886
    ),
    (
        -93.9725841,
        45.1703272
    ),
    (
        -93.8721739,
        45.2993207
    ),
    (
        -94.1858375,
        45.4236314
    ),
    (
        -94.3866053,
        45.5731127
    )
]
boundary_polygon = Polygon(polygon_coords)
# -----------------

# Load JSON
with open(input_file, "r", encoding="utf-8") as f:
    data = json.load(f)

# The buildings list is under "buildings"
buildings_list = data.get("buildings", [])

kept_buildings = []

for b in buildings_list:
    # Make sure b is a dict and has 'b' key
    if not isinstance(b, dict) or "b" not in b:
        continue

    minlon, minlat, maxlon, maxlat = b["b"]
    b["b"] = [round(x, 6) for x in b["b"]]

    # Four corners of building bbox
    corners = [
        (minlon, minlat),
        (minlon, maxlat),
        (maxlon, minlat),
        (maxlon, maxlat),
    ]

    # Keep building if all corners inside polygon
    if all(boundary_polygon.covers(Point(c)) for c in corners):
        kept_buildings.append(b)

# Replace buildings in the JSON object
data["buildings"] = kept_buildings

# Write filtered output
with open(output_file, "w", encoding="utf-8") as out:
    json.dump(data, out, separators=(',', ':'))

print(f"Kept {len(kept_buildings)} of {len(buildings_list)} buildings")