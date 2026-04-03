'''This script runs a mapmatch tool (OSRM) on a file created by script 1-geraTTSroutes3.py and generates two additiona columns to it: longitudeMM and latitudeMM, which are coords for the mapmatched points.'''
#leva cerca de 6 horas pra rodar o banco completo

#import geopandas as gpd
import pandas as pd
import requests
from tqdm import tqdm

url='http://127.0.0.1:5000'
tolerance = 10

file_in = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_Routes_v1c.csv"
file_out = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_Routes_sai_v1c.csv"

file_in = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\SurveyData\DataFromRP\Lote2\Al Sawaid Al Qataria Transport - GPS Raw Data\TTS_Routes_Sawaid.csv"
file_out = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\SurveyData\DataFromRP\Lote2\Al Sawaid Al Qataria Transport - GPS Raw Data\TTS_Routes_sai_Sawaid.csv"


db_points = pd.read_csv(file_in)
#print(raw.head())
trips = pd.unique(db_points["Trip_ID"])
#print(trips)
tqdm_trips=tqdm(trips)

for trip in tqdm_trips:
    tqdm_trips.set_description(f'trip {trip}')
    #print(trip)
    #create list of raw coordinates
    dbatu = db_points.loc[db_points["Trip_ID"]==trip]
    db1 = dbatu[['longitude','latitude']]
    coordinate_str = db1.to_string(header=False, index=False)
    coordinate_str=coordinate_str.replace("\n",";").replace(" ",",")

    radius = ['{}'.format(tolerance)]
    radius_str = ';'.join(radius*len(db1))
    service_url = '/match/v1/driving/{}'.format(coordinate_str)
    request_url = url + service_url
    payload = {'geometries': 'geojson', 'steps': 'false', 'radiuses': radius_str, 'overview':'simplified', 'gaps':'ignore'}
    r = requests.get(request_url, params=payload)
    results = r.json()
    lendb = len(dbatu)
    #dbresul = pd.DataFrame.from_dict(results)
    #print(results)
    #print(request_url, payload)
    #print(db1.shape)
    #print(db1.head())

    '''point_list = []
    try:
        for match in results['matchings']:
            coords = match['geometry']['coordinates']
            point_list += [(coord[0], coord[1]) for coord in coords]
    except:
        pass
    print(len(db1), len(point_list))
    #db1['longitudeMM'] = point_list
    #print(db1.head())'''

    lon_list = []
    lat_list = []
    try:
        for match in results['tracepoints']:
            if match:
                coords = match['location']
                lon_list.append(coords[0])
                lat_list.append(coords[1])
            else:
                lon_list.append(0)
                lat_list.append(0)
    except:
        pass
    #print(len(db1), len(lon_list))
    #print(len(db_points.loc[db_points["Trip_ID"]==trip]), len(lon_list))
    #print(point_list)
    if lendb==len(lon_list):
        db_points.loc[db_points["Trip_ID"]==trip,'latitudeMM'] = lat_list
        db_points.loc[db_points["Trip_ID"]==trip,'longitudeMM'] = lon_list
    else:
        db_points.loc[db_points["Trip_ID"]==trip,'latitudeMM'] = [0]*lendb
        db_points.loc[db_points["Trip_ID"]==trip,'longitudeMM'] = [0]*lendb
        #print("Error - No Mapmatching possible for trip ", trip)

#print(db_points)
db_points.to_csv(file_out, index=None)
    #db1['longitudeMM'] = lon_list
    #db1['latitudeMM'] = lat_list

    #print(point_list)
    #exit()


    #ds1 = db1['longitude'].squeeze()
    #print(type(ds1))
    #ldb1 = db1.tolist()
    #print(zip(dbatu['longitude'],dbatu['latitude']))
    #coordinates = '{},{}'.format(geom.x(), geom.y())
    #coordinate_list.append(coordinates)
