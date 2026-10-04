import arcpy
import os
project_folder= r"C:\sonali\Programming\Ex5"
input_folder = r"C:\sonali\Programming\Ex5\DATA"
output_folder= r"C:\sonali\Programming\Ex5\output_new"
BOUNDARY = os.path.join(input_folder,"BOUNDARY.shp")
BUILDINGS = os.path.join(input_folder,"BUILDINGS.shp")
POFW = os.path.join(input_folder,"POFW.shp")
RAILWAYS = os.path.join(input_folder,"RAILWAYS.shp")
ROADS = os.path.join(input_folder, "ROADS.shp")
WATERBODIES = os.path.join(input_folder,"WATERBODIES.shp")
arcpy.env.workspace = project_folder
arcpy.env.overwriteOutput = True                 #set the output environment setup
arcpy.env.extent= None  

roads = os.path.join(input_folder, "ROADS.shp")
pofw = os.path.join(input_folder, "POFW.shp")
class_field = "fclass"
road_class = "primary"
distance_m = 200
for path in [roads, pofw]:
    if not arcpy.Exists(path):
        raise FileNotFoundError(path)
    if arcpy.Describe(path).spatialReference.name == "Unknown":
        raise ValueError("Unknown CRS: " + path)

fields = {f.name.lower(): f.name for f in arcpy.ListFields(roads)}
if class_field.lower() not in fields:
    raise ValueError("Inspect road fields: " + str(list(fields)))
class_field = fields[class_field.lower()]

road_layer = arcpy.management.MakeFeatureLayer(
    roads, "roads_ex06"
).getOutput(0)

field_sql = arcpy.AddFieldDelimiters(roads, class_field)
value_sql = road_class.replace("'", "''")
where = f"{field_sql} = '{value_sql}'"

arcpy.management.SelectLayerByAttribute(
    road_layer, "NEW_SELECTION", where
)
attribute_count = int(arcpy.management.GetCount(road_layer)[0])
print("Attribute query:", where)
print("Attribute matches:", attribute_count)
arcpy.management.SelectLayerByLocation(
    in_layer=road_layer,
    overlap_type="WITHIN_A_DISTANCE_GEODESIC",
    select_features=pofw,
    search_distance=f"{distance_m} Meters",
    selection_type="SUBSET_SELECTION"
)
selected_count = int(arcpy.management.GetCount(road_layer)[0])

output = os.path.join(output_folder, "Primary_near_POFW_200m.shp")
arcpy.management.CopyFeatures(road_layer, output)
saved_count = int(arcpy.management.GetCount(output)[0])

assert saved_count == selected_count
assert selected_count <= attribute_count

print("Combined matches:", selected_count)
print("Saved records:", saved_count)
print("Saved:", output)
arcpy.management.Delete(road_layer)



