import pandas as pd
import geopandas as gpd

def poe_velocidade(linha):
    retorno=0
    if linha['maxspeed']>0:
        retorno = linha['maxspeed']
    elif linha['fclass'] == 'trunk' or linha['fclass'] == 'trunk_link':
        retorno = 100
    elif linha['fclass'] == 'primary':
        retorno = 80
    elif linha['fclass'] == 'secondary' or linha['fclass'] == 'secondary_link':
        retorno = 60
    elif linha['fclass'] == 'motorway':
        retorno = 110
    else:
        retorno = 20
    return retorno 

file_in1 = r"C:\Users\egerm\Downloads\OSM-Nordeste\CentroOeste\gis_osm_roads_free_1.shp"
file_in2 = r"C:\Users\egerm\Downloads\OSM-Nordeste\Nordeste\gis_osm_roads_free_1.shp"
file_in3 = r"C:\Users\egerm\Downloads\OSM-Nordeste\Norte\gis_osm_roads_free_1.shp"
file_in4 = r"C:\Users\egerm\Downloads\OSM-Nordeste\Sudeste\gis_osm_roads_free_1.shp"
file_in5 = r"C:\Users\egerm\Downloads\OSM-Nordeste\Sul\gis_osm_roads_free_1.shp"

file_out = r"C:\Users\egerm\Downloads\OSM-Nordeste\gis_osm_roads_free_1_Brasil.shp"

print("lendo os arquivos shp")
db_in1 = gpd.read_file(file_in1)
db_in2 = gpd.read_file(file_in2)
db_in3 = gpd.read_file(file_in3)
db_in4 = gpd.read_file(file_in4)
db_in5 = gpd.read_file(file_in5)

print("Concatenando os arquivos")
db_in = pd.concat([db_in1,db_in2,db_in3,db_in4,db_in5])

#db_in = db_in1.append(db_in2)
#db_in = db_in.append(db_in3)
#db_in = db_in.append(db_in4)
#db_in = db_in.append(db_in5)
print("filtrando as rodovias")
db_in_rod = db_in[db_in['fclass'].isin(['trunk','trunk_link','primary','secondary','secondary_link','motorway'])]

db_in_rod["Velocidade"] = db_in_rod.apply(poe_velocidade, axis=1)

print("salvando o arquivo")
db_in_rod.to_file(file_out)
