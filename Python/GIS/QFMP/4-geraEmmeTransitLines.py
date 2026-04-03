'''Script to generate one Emme Transit line for each route in shapefile created by script 3-Create_trip_lines.py'''

#https://gis.stackexchange.com/questions/413737/geopandas-how-to-associate-a-point-to-a-linestring-using-the-original-linestrin

#leva cerca de 1h para rodar o banco completo



import pandas as pd
import geopandas as gpd
from shapely.geometry import LineString, Point
from tqdm import tqdm

def point_len(point):
    return trip.project(point, normalized=True)

file_in_nodes = r"D:\TTC\ProjetosAtivos\QFMP\ShapeFiles\Emme\OSM2Emme_directions_nodes.shp"
file_in_triplines = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_Routes_trips_v1c.shp"
file_out = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_EmmeTransitLines_v1c.txt"

db_triplines = gpd.read_file(file_in_triplines)
db_nodes = gpd.read_file(file_in_nodes)

if not db_triplines.has_sindex:
    db_triplines.sindex
if not db_nodes.has_sindex:
    db_nodes.sindex

db_nodes['geometry'] = db_nodes.geometry.buffer(0.00001)

#print('Projections:', '\nnodes: ',db_nodes.crs, '\nlines: ',db_triplines.crs)

#fill vector with node data


trips = pd.unique(db_triplines["Trip_ID"])
tqdm_trips=tqdm(trips)

with open(file_out,"w") as fo:
    fo.write("t lines init")
    for trip in tqdm_trips:
        dbatu = db_triplines[db_triplines["Trip_ID"]==trip]

        join = gpd.sjoin(dbatu, db_nodes, how = 'inner', predicate ='intersects', rsuffix='right')
        if len(join)>1:
            #print(join[["X","Y"]])
            #join["Point"] = join.apply(lambda row: Point(row["X"],row["Y"]), axis=1)
            join["Point_lst"] = list(zip(join["X"], join["Y"]))
            join["Point"] = join["Point_lst"].apply(Point)

            join["Line"] = join["geometry"].apply(LineString)
            join["Point_dist"] = join.apply(lambda row: row.Line.project(row.Point, normalized=True), axis=1)
            #pd.set_option('display.max_columns',None)
            #print(join.head)
            #input("Press Enter to continue...")

            '''
            print("trip: ",trip)
            print(dbatu)
            print(join.describe())
            input("Press Enter to continue...")

            #join["Point_dist"] = join["Point"].apply(point_len)

            vdist = []
            for record in join:
                no = Point((record["X"] ,record["Y"]))
                dist = trip.project(no, normalized=True)
                vdist.append(dist)

            dnos = zip(join,vdist)
            lnos = list(dnos)
            slnos = sorted(lnos, key = lambda x: x[1])
            '''
            #join1 = join.sort_values(by=['Point_dist'])
            fo.write("\na line="+trip+" mode=b veh=1 hdw=1 spd=1 descr='Obtained from GPS' ut1="+str(join["trip_time_"].values[0])+" ut2=0 ut3=0\n path=ignore")
            strout_ant=""
            for index,no_itin in join.sort_values(by=['Point_dist']).iterrows():
                strout = str(no_itin['ID'])
                if strout != strout_ant:        #avoid duplicated nodes
                    fo.write('\n '+strout)
                strout_ant = strout
                #if index%8 == 0: #break line every 8 nodes
                #    fo.write('\n')
            #exit()
            