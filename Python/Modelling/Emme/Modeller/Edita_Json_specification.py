import json
json_file = open('C:/Users/eduardo.germani/Desktop/Metr05/Emme/Specifications/JL24camadasDD2.ems', 'r')
json_obj = json.load(json_file)
json_file.close()

for dd in json_obj["journey_levels"]:
    dd["waiting_time"]["perception_factor"] = 1.5

json_file_out = open('C:/Users/eduardo.germani/Desktop/Metr05/Emme/Specifications/JL24camadasDD2a.ems', 'w')
json.dump(json_obj, json_file_out)
json_file_out.close()
