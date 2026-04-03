'''Script to complement 3-Create_trip_lines2.py adding column with nearest land plan parcels at origin and destination of each trip.'''

import pandas as pd
import geopandas as gpd
from shapely.geometry import Point, Polygon


lpp_in = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\ShapeFiles\Landplan_Parcels_EPSG4326.shp"
file_in = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_Routes_trips_v1c.shp"
file_out_shp = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_Routes_trips_v1c.shp"
file_out_csv = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_Routes_trips_v1c.csv"

db_lpp = gpd.read_file(lpp_in)
db_lpp = db_lpp[['LAND_ID','geometry']]
db_lpp.to_crs(28600, inplace=True)
db_lin = gpd.read_file(file_in)
#db_lin.set_index('Trip_ID', inplace=True)

db_lin["first"] = db_lin.geometry.apply(lambda x: x.boundary[0] if len(x.boundary)>=2 else Point(0, 0))
db_lin["last"] = db_lin.geometry.apply(lambda x: x.boundary[-1] if len(x.boundary)>=2 else Point(0, 0))

#sjoin in first
db_lin.set_geometry('first', inplace=True)
db_lin.to_crs(28600, inplace=True)
db_lin = gpd.sjoin_nearest(db_lin, db_lpp, how='left', max_distance=1000)
db_lin = db_lin.rename(columns={"LAND_ID": "ori_lpp"})
db_lin.drop(["index_right"], axis=1, inplace=True)

#sjoin in last
db_lin.set_geometry('last', inplace=True)
db_lin.to_crs(28600, inplace=True)
db_lin2 = gpd.sjoin_nearest(db_lin, db_lpp, how='left',max_distance=1000 )
db_lin2 = db_lin2.rename(columns={"LAND_ID": "dest_lpp"})

db_lin2.set_geometry('geometry', inplace=True)
db_lin2.drop(["first", "last", "index_right"], axis=1, inplace=True)
db_lin2.drop_duplicates(subset="Trip_ID", keep="first", inplace=True)

#print(db_lin2.dtypes)

db_lin2.to_file(file_out_shp)
db_lin2.to_csv(file_out_csv)
