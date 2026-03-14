import json
import re

input_file = "roads_original.geojson"
output_file = "roads.geojson"

# Cardinal directions
direction_map = {
    "North": "N",
    "South": "S",
    "East": "E",
    "West": "W",
    "Northeast": "NE",
    "Northwest": "NW",
    "Southeast": "SE",
    "Southwest": "SW"
}

# Street types (common USPS abbreviations)
street_type_map = {
    "Street": "St",
    "Avenue": "Ave",
    "Boulevard": "Blvd",
    "Drive": "Dr",
    "Road": "Rd",
    "Lane": "Ln",
    "Court": "Ct",
    "Place": "Pl",
    "Circle": "Cir",
    "Terrace": "Ter",
    "Parkway": "Pkwy",
    "Highway": "Hwy",
    "Trail": "Trl",
    "Way": "Way"
}

# Compile regex patterns (whole word only)
direction_pattern = re.compile(r'\b(' + '|'.join(direction_map.keys()) + r')\b')
street_pattern = re.compile(r'\b(' + '|'.join(street_type_map.keys()) + r')\b')

def abbreviate_name(name):
    if not isinstance(name, str):
        return name

    name = direction_pattern.sub(lambda m: direction_map[m.group(0)], name)
    name = street_pattern.sub(lambda m: street_type_map[m.group(0)], name)

    return name


with open(input_file, "r", encoding="utf-8") as f:
    data = json.load(f)

features = data.get("features", [])

for feature in features:
    props = feature.get("properties", {})
    if "name" in props:
        props["name"] = abbreviate_name(props["name"])

# Write compact output
with open(output_file, "w", encoding="utf-8") as out:
    json.dump(data, out, separators=(',', ':'))

print(f"Processed {len(features)} road features.")