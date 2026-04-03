# The following example illustrates accessing the path file data
import inro.emme.analysis.pathfile as _pathfile
import os
from itertools import izip as _izip

emmebank = inro.modeller.Modeller().emmebank
scenario = emmebank.scenario(3001)
network = scenario.get_network()
emmebank_dir = os.path.dirname(emmebank.path)
file_name = os.path.join(emmebank_dir, "PATHS_s3001_c1")

path_data = _pathfile.PathFile(file_name, scenario, network)
for orig, dest, volumes, paths in path_data:
    for vol, path in _izip(volumes, paths):
        pass

#The following example illustrates a select-link analysis, saving the selected volumes (flows) on the links:

from itertools import izip as _izip

selected_link = network.link(600, 601)
network.create_attribute("LINK", "selected_volume")
for orig, dest, volumes, paths in path_data:
    for vol, path in _izip(volumes, paths):
        if selected_link in path:
            for link in path:
                link.selected_volume += vol

attribute = scenario.create_extra_attribute("LINK", "@sellv")
attribute.description = "Selected link volumes"
values = network.get_attribute_values("LINK", ["selected_volume"])
scenario.set_attribute_values("LINK", ["@sellv"], values)

#The following example illustrates computing the average distance travelled for all O-D pairs:

import inro.emme.matrix as _matrix
from itertools import izip as _izip

od_distance = _matrix.MatrixData([scenario.zone_numbers] * 2, type='f')

path_data = _pathfile.PathFile(file_name, scenario, network)
for orig, dest, volumes, paths in path_data:
    veh_kms = 0
    for vol, path in _izip(volumes, paths):
        veh_kms += sum(link.length for link in path) * vol
    avg_dist = veh_kms / sum(volumes)
    od_distance.set(orig, dest, avg_dist)

new_id = emmebank.available_matrix_identifier("FULL")
new_mat = emmebank.create_matrix(new_id)
new_mat.name = "avgdis"
new_mat.description = "Computed average travelled distance"
new_mat.set_data(od_distance)

 
