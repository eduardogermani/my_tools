import pandas as pd
import geopandas as gpd
from shapely.geometry import LineString, Point
import requests
import numpy as np
from tqdm import tqdm
from datetime import datetime
from shapely import wkt
from pyproj import Geod

def trip_len(line):
    #line_string = wkt.loads('LINESTRING('+line+')')
    line_string = wkt.loads(line)
    geod = Geod(ellps="WGS84")
    return geod.geometry_length(line_string)

def time_dif(strdt1, strdt2):
    if isinstance(strdt1, str) and isinstance(strdt2, str):
        timedif = datetime.strptime(strdt2, '%Y-%m-%d %H:%M:%S')-datetime.strptime(strdt1, '%Y-%m-%d %H:%M:%S')
        return timedif.total_seconds()
    else:
        return np.NaN

file_in = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_Routes_trips.shp"
zones_in = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\ShapeFiles\ZONAS_Corrigidas1.shp"

db_zones = gpd.read_file(zones_in)
gdb_out = gpd.read_file(file_in)

#compute trip len and trip time
gdb_out["trip_time_s"] = gdb_out.apply(lambda x: time_dif(x.ori_dt, x.dest_dt), axis=1)
gdb_out["trip_len_m"] = gdb_out["geometry"].to_wkt().apply(trip_len)

# compute dwell time at origin (using detination DT from previous trip)
gdb_out["prev_dest_dt"] = gdb_out.groupby("ID")["dest_dt"].shift(1)
gdb_out["ori_dwt"] = gdb_out.apply(lambda x: time_dif(x.prev_dest_dt, x.ori_dt), axis=1) 
gdb_out.drop(["prev_dest_dt"], axis=1)

# find origin and destination zones
gdb_out["first"] = gdb_out.geometry.apply(lambda x: x.boundary[0] if len(x.boundary)>=2 else Point(0, 0))
gdb_out["last"] = gdb_out.geometry.apply(lambda x: x.boundary[-1] if len(x.boundary)>=2 else Point(0, 0))
#Geocode origins
gdb_first = gdb_out.set_geometry("first") 
gdb_tmp = gpd.sjoin(gdb_first, db_zones, how="left", op="within")
gdb_tmp["ori_zone"] = gdb_tmp["NO"]
gdb_out.merge(gdb_tmp[["id2","ori_zone"]], how="left", on="id2")
#Geocode destinations
gdb_last = gdb_out.set_geometry("last") 
gdb_tmp = gpd.sjoin(gdb_last, db_zones, how="left", op="within")
gdb_tmp["dest_zone"] = gdb_tmp["NO"]
gdb_out.merge(gdb_tmp[["id2","dest_zone"]], how="left", on="id2")

pd.set_option('display.max_columns', None)
pd.set_option('display.max_colwidth', None)
pd.set_option('display.width', None)
print(gdb_out.loc[:,gdb_out.columns != "geometry"])

