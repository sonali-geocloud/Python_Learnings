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
arcpy.env.extent= None                 #for specifying the extent of work, if anyfile out of extent is created then dont show it,not needed tho.
distances = [500,100,200]
clip_layers = [
    "ROADS",
    "WATERBODIES",
    "RAILWAYS",
    "BUILDINGS"
]

# Process all four feature types for each buffer distance.
for distance in distances:
    buffer_output = os.path.join(output_folder, f"pofw_buffer_{distance}m.shp")
    arcpy.analysis.Buffer(
        in_features=POFW,
        out_feature_class=buffer_output,
        buffer_distance_or_field=f"{distance} Meters",
        dissolve_option="ALL",
        method="GEODESIC"
    )

    for layer in clip_layers:
        input_layer = os.path.join(input_folder, f"{layer}.shp")
        clipped_output = os.path.join(
            output_folder,
            f"{layer}_clip_{distance}m.shp"
        )
        arcpy.analysis.Clip(
            in_features=input_layer,
            clip_features=buffer_output,
            out_feature_class=clipped_output
        )
        count = int(arcpy.management.GetCount(clipped_output)[0])
        print(f"Number of features in {clipped_output}: {count}")

print("\nAnalysis completed.")
print(f"All outputs are saved in: {output_folder}")

