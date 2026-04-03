'''Script to complement 3-Create_trip_lines2.py adding column with nearest land plan parcels at origin and destination of each trip.'''

import pandas as pd
import geopandas as gpd
from shapely.geometry import Point, Polygon


Zone_in = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\ShapeFiles\ZONAS_Corrigidas1.shp"
PD_in = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\Pickup_Delivery.csv"

file_out_shp = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_Routes_trips_v1c.shp"
file_out_csv = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_Routes_trips_v1c.csv"

gdb_zones = gpd.read_file(Zone_in)
if not gdb_zones.has_sindex:
    gdb_zones.sindex

db_points = pd.read_csv(PD_in)
gdb_PD =gpd.GeoDataFrame(
    db_points, geometry=gpd.points_from_xy(db_points.longitude, db_points.latitude), crs=gdb_zones.crs)
if not gdb_PD.has_sindex:
    gdb_PD.sindex

gdb_PD_zone = gpd.sjoin(gdb_PD, gdb_zones, how='left', predicate ='within')



'''
db_lin2.to_file(file_out_shp)
db_lin2.to_csv(file_out_csv)
'''
