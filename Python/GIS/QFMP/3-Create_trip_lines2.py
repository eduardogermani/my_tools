'''Script thar reads the file created by scritp 2-Mapmatch_points.py and generates a shapefile containing one LineStrig per route.
It uses OSRM tool again because of the parameter "overview:full" that adds more precision to the trip line by adding dummy nodes, not only those from GPS coords.'''
#leva aprox 2h pra rodas o banco completo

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


url='http://127.0.0.1:5000'
tolerance = 10

file_in = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_Routes_sai_v1c.csv"
zones_in = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\ShapeFiles\ZONAS_Corrigidas1.shp"
file_out = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_Routes_trips_v1c.shp"

file_in = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\SurveyData\DataFromRP\Lote2\Al Sawaid Al Qataria Transport - GPS Raw Data\TTS_Routes_sai_Sawaid.csv"
file_out = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\SurveyData\DataFromRP\Lote2\Al Sawaid Al Qataria Transport - GPS Raw Data\TTS_Routes_trips_Sawaid.shp"


db_points = pd.read_csv(file_in)
db_zones = gpd.read_file(zones_in)
gdb_out = gpd.GeoDataFrame(columns=['Vehicle_ID','Trip_ID', 'ori_dwt', 'ori_dt', 'ori_zone', 'dest_dt', 'dest_zone', 'trip_len_m', 'trip_time_s', 'geometry'], geometry='geometry')

if not db_zones.has_sindex:
    db_zones.sindex

#print(raw.head())
trips = np.sort(db_points["Trip_ID"].unique())
#trips = db_points.sort_values('Trip_ID').unique(db_points["Trip_ID"])
vline_trip = []
#print(trips)
tqdm_trips=tqdm(trips)

for trip in tqdm_trips:
    tqdm_trips.set_description(f'trip {trip}')
    #print(trip)
    #create list of raw coordinates
    dbatu = db_points.loc[(db_points["Trip_ID"]==trip) & (db_points["latitudeMM"]!=0)]
    if dbatu.empty:
        continue
    db1 = dbatu[['longitude','latitude']]
    coordinate_str = db1.to_string(header=False, index=False)
    coordinate_str=coordinate_str.replace("\n",";").replace(" ",",")


    mfirstdt = dbatu.iloc[0,3]
    mlastdt= dbatu.iloc[-1,3]
    mID = dbatu.iloc[0,0]
    #dtdif = datetime.strptime(mlastdt, '%Y-%m-%d %H:%M:%S')-datetime.strptime(mfirstdt, '%Y-%m-%d %H:%M:%S').total_seconds()



    radius = ['{}'.format(tolerance)]
    radius_str = ';'.join(radius*len(db1))
    service_url = '/match/v1/driving/{}'.format(coordinate_str)
    request_url = url + service_url
    payload = {'geometries': 'geojson', 'steps': 'false', 'radiuses': radius_str, 'overview':'full', 'gaps':'ignore'}
    r = requests.get(request_url, params=payload)
    results = r.json()
    lendb = len(dbatu)

    point_list = []
    
    try:
        if results['matchings']:
            coords = results['matchings'][0]['geometry']['coordinates']
            #point_list = [Point(coord[0], coord[1]).wkt for coord in coords]
            point_list = [(coord[0], coord[1]) for coord in coords]
            if len(point_list)>=2:
                line_trip = LineString(point_list)
                vline_trip.append({'Vehicle_ID': mID, 'Trip_ID':trip, 'ori_dt':mfirstdt, 'dest_dt':mlastdt, 'geometry':line_trip})
                #newline = pd.Series([trip, mfirstdt, mlastdt, line_trip], index=['Trip_ID', 'initial_dt', 'final_dt', 'geometry'])
                #gdb_out = gpd.GeoDataFrame( pd.concat([gdb_out, newline.to_frame().T], ignore_index=True))
    except:
        pass
    #print(gdb_out.head())
    #print(point_list)
print("# trips before treatment: ", len(vline_trip))

if vline_trip:
    gdb_out = gpd.GeoDataFrame(vline_trip, crs="EPSG:4326")
    #gdb_out.to_file(file_out)
    
    #compute trip len and trip time
    gdb_out["trip_time_s"] = gdb_out.apply(lambda x: time_dif(x.ori_dt, x.dest_dt), axis=1)
    gdb_out["trip_len_m"] = gdb_out["geometry"].to_wkt().apply(trip_len)

    # compute dwell time at origin (using detination DT from previous trip)
    gdb_out["prev_dest_dt"] = gdb_out.groupby("Vehicle_ID")["dest_dt"].shift(1)
    gdb_out["ori_dwt"] = gdb_out.apply(lambda x: time_dif(x.prev_dest_dt, x.ori_dt), axis=1) 
    #gdb_out.drop(["prev_dest_dt"], axis=1)

    '''# find origin and destination zones
    origin = gdb_out[["Trip_ID","geometry"]]
    origin["first"] = origin.geometry.apply(lambda x: x.boundary[0] if len(x.boundary)>=2 else Point(0, 0))
    origin["last"] = origin.geometry.apply(lambda x: x.boundary[-1] if len(x.boundary)>=2 else Point(0, 0))
    #Geocode origins
    origin["geometry"] = origin["first"]
    gdb_tmp = gpd.sjoin(origin, db_zones, how="left", op="within")
    gdb_out["ori_zone"] = gdb_tmp["NO"]
    #Geocode destinations
    origin["geometry"] = origin["last"]
    gdb_tmp = gpd.sjoin(origin, db_zones, how="left", op="within")
    gdb_out["dest_zone"] = gdb_tmp["NO"]'''


    # find origin and destination zones
    gdb_out["first"] = gdb_out.geometry.apply(lambda x: x.boundary[0] if len(x.boundary)>=2 else Point(0, 0))
    gdb_out["last"] = gdb_out.geometry.apply(lambda x: x.boundary[-1] if len(x.boundary)>=2 else Point(0, 0))
    #Geocode origins
    gdb_first = gdb_out.set_geometry("first") 
    gdb_tmp = gpd.sjoin(gdb_first, db_zones, how="left", op="within")
    gdb_tmp["ori_zone"] = gdb_tmp["NO"]
    gdb_out = gdb_out.merge(gdb_tmp[["Trip_ID","ori_zone"]], how="left", on="Trip_ID")
    #Geocode destinations
    gdb_last = gdb_out.set_geometry("last") 
    gdb_tmp = gpd.sjoin(gdb_last, db_zones, how="left", op="within")
    gdb_tmp["dest_zone"] = gdb_tmp["NO"]
    gdb_out = gdb_out.merge(gdb_tmp[["Trip_ID","dest_zone"]], how="left", on="Trip_ID")
    gdb_out.drop(["first", "last"], axis=1, inplace=True)

    #print(gdb_out)
    #print(gdb_out.dtypes)

    gdb_out.to_file(file_out)
    print("# trips after data treatment: ", len(gdb_out.index))
