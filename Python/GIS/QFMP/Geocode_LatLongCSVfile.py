#Esse script precisa ser revisto pois nao esta funcionando (nao acha nada)

import pandas as pd
import geopandas as gpd

file_in = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Tabelas\PesquisasOD\CorrelaoesOD.csv"
zones_in = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Shapefiles\ZoneamentoIFC_Corrigido4.shp"
file_out = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Shapefiles\ZoneamentoIFC_Corrigido4DDD.shp"
file_outCSV = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Shapefiles\ZoneamentoIFC_Corrigido4DDD.csv"

db_points = pd.read_csv(file_in)
gdb_zones = gpd.read_file(zones_in)
#gdb_out = gpd.GeoDataFrame(columns=['Vehicle_ID','Trip_ID', 'ori_dwt', 'ori_dt', 'ori_zone', 'dest_dt', 'dest_zone', 'trip_len_m', 'trip_time_s', 'geometry'], geometry='geometry')

gdb_points =gpd.GeoDataFrame(
    #db_points, geometry=gpd.points_from_xy(db_points.Longitude, db_points.Latitude), crs=gdb_zones.crs)
    db_points, geometry=gpd.points_from_xy(db_points.Latitude, db_points.Longitude), crs=gdb_zones.crs)

if not gdb_zones.has_sindex:
    gdb_zones.sindex

#Geocode origins
gdb_tmp = gpd.sjoin(gdb_points, gdb_zones, how="left", op="within")

gdb_tmp.to_csv(file_outCSV, index=False)
gdb_tmp.to_file(driver='ESRI Shapefile', filename=file_out)

