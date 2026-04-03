"""Script para preencher o banco de dados da pesquisa OD de SP com o numero das microzonas a partir das coordenadas das Origens e Destinos"""
import pandas as pd
import geopandas as gpd
from shapely.geometry import Point

file_in_OD = r"D:\TTC\ProjetosAtivos\ArenaAnhembi\OD\pesquisaOD2.csv"
file_in_Zones = r"D:\TTC\ProjetosAtivos\ArenaAnhembi\OD\SubZonas\Sub_Zonas_2017.shp"
file_out_OD = r"D:\TTC\ProjetosAtivos\ArenaAnhembi\OD\pesquisaOD_sai.csv"

db_OD = pd.read_csv(file_in_OD)
db_OD["geometry"]=Point(0,0)
gdb_OD = gpd.GeoDataFrame(db_OD, geometry='geometry', crs=31983)

db_zones = gpd.read_file(file_in_Zones)
db_zones = db_zones[['Num_Zona_T','geometry']]
#db_zones.to_crs({'init': 'epsg:31983'}, inplace=True)
if not db_zones.has_sindex:
    db_zones.sindex

#acha a zona de origem
gdb_OD["PointO"] = gdb_OD.apply(lambda x: Point(x.Coo_x_Ori, x.Coo_y_Ori), axis=1)
gdb_OD.set_geometry('PointO', crs=31983, inplace=True)
#gdb_OD.to_crs(crs=31983, inplace=True)
gdb_OD = gpd.sjoin(gdb_OD,db_zones, how="left")
gdb_OD = gdb_OD.rename(columns={"Num_Zona_T": "Zona2259_O"})
gdb_OD.drop(["index_right"], axis=1, inplace=True)

#acha a zona de destino
gdb_OD["PointD"] = gdb_OD.apply(lambda x: Point(x.Coo_x_Des, x.Coo_y_Des), axis=1)
gdb_OD.set_geometry('PointD', crs=31983, inplace=True)
#gdb_OD.to_crs(crs=31983, inplace=True)
gdb_OD2 = gpd.sjoin(gdb_OD,db_zones, how="left")
gdb_OD2 = gdb_OD2.rename(columns={"Num_Zona_T": "Zona2259_D"})
gdb_OD2.drop(["index_right"], axis=1, inplace=True)

#db_OD2.set_geometry('geometry', inplace=True)
gdb_OD2.drop(["PointO", "PointD", "geometry"], axis=1, inplace=True)
#db_OD2.drop_duplicates(subset="Trip_ID", keep="first", inplace=True)

#print(db_lin2.dtypes)

#db_lin2.to_file(file_out_shp)
gdb_OD2.to_csv(file_out_OD)
