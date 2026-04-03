from optparse import Values
import pandas as pd
import geopandas as gpd
import numpy as np
from datetime import datetime
import time
from statistics import mean, median
from tqdm import tqdm
from shapely.geometry import LineString, Point
from pyproj import Geod
from scipy.spatial import cKDTree

def trip_len(line):
    #line_string = wkt.loads('LINESTRING('+line+')')
    geod = Geod(ellps="WGS84")
    return geod.geometry_length(line)

def ckdnearest(gdA, gdB):
    nA = np.array(list(gdA.geometry.apply(lambda x: (x.x, x.y))))
    nB = np.array(list(gdB.geometry.apply(lambda x: (x.x, x.y))))
    btree = cKDTree(nB)
    dist, idx = btree.query(nA, k=1)
    gdB_nearest = gdB.iloc[idx].drop(columns="Trip_ID").reset_index(drop=True)
    gdf = pd.concat(
        [
            gdA.drop(columns="geometry").reset_index(drop=True),
            gdB_nearest,
        ], 
        axis=1)
    return gdf



pd.set_option('display.max_columns',None)
start_time = time.time()

file_in_network = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Shp\Emme\OSM2Emme_directions.shp"
file_in_GPSmm = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_Routes_sai_v1c.csv"
file_in_segment = r"D:\TTC\ProjetosAtivos\QFMP\Emme\RedeOSM\Database\transit_lines_4_out.csv"
file_in_EMnodes = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Shp\Emme\OSM2Emme_directions_nodes.shp"

file_out_df_lnk = "D:/DATA/TTC Engenharia/ET - Equipe - General/QFMP_01/TEC/Surveys/TTS/Scripts/df_linksA.csv"
file_out_network = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Shp\Emme\OSM2Emme_directions_sai_v1c_lab1A.shp"
file_out_networkCSV = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Shp\Emme\OSM2Emme_directions_sai_v1c_lab1A.csv"

print("Open Network Shapefile")
gdb_network = gpd.read_file(file_in_network)
if not gdb_network.has_sindex:
    gdb_network.sindex
gdb_network["EM_ID"] = gdb_network.apply(lambda row: str(row["EM_INODE"]) +"-"+str(row["EM_JNODE"]), axis=1)
#gdb_network["EM_INODE_COORD"] = gdb_network.geometry.apply(lambda x: x.boundary[0] if len(x.boundary)>=2 else Point(0, 0))
#gdb_network["EM_JNODE_COORD"] = gdb_network.geometry.apply(lambda x: x.boundary[-1] if len(x.boundary)>=2 else Point(0, 0))

print("Open GPS Shapefile")
db_points = pd.read_csv(file_in_GPSmm)
gdb_GPSmm =gpd.GeoDataFrame(
    db_points, geometry=gpd.points_from_xy(db_points.longitudeMM, db_points.latitudeMM), crs=gdb_network.crs
)
if not gdb_GPSmm.has_sindex:
    gdb_GPSmm.sindex
gdb_GPSmm['dt_dt'] = pd.to_datetime(gdb_GPSmm['dt'], infer_datetime_format=True)

print("Open Emme Nodes Shapefile")
gdb_EMnodes = gpd.read_file(file_in_EMnodes)
print(gdb_EMnodes.crs)
if not gdb_EMnodes.has_sindex:
    gdb_EMnodes.sindex

print("Open TransitSegments csv")
db_segments = pd.read_csv(file_in_segment)
gdb_segments = gpd.GeoDataFrame(db_segments)
gdb_segments = gdb_segments.merge(gdb_EMnodes[["ID","geometry"]], how="left", left_on="NODE", right_on="ID").drop("ID",axis=1).set_geometry("geometry").set_crs(epsg=4326)

#################################################


df_links = pd.DataFrame(columns=('TRIP_ID','I_NODE', 'NODE', 'EM_ID', 'dt_dt', 'Avg_speed'))

gdb_teste = gdb_segments.loc[gdb_segments['TRIP_ID']=='DB-114624_000001']

tqdm_trips=tqdm(gdb_segments["TRIP_ID"].unique())


for tripid in tqdm_trips:
    tqdm_trips.set_description(f'trip {tripid}')
    #print("trip: ",tripid)
    gdb_segments_atu = ckdnearest(gdb_segments[gdb_segments["TRIP_ID"]==tripid],gdb_GPSmm.loc[gdb_GPSmm["Trip_ID"]==tripid, ["Trip_ID","dt_dt","speed", "geometry"]])

    #gdb_segments_atu['Time_diff_s'] = abs(gdb_segments_atu.loc[~gdb_segments_atu["Time_diff"].isna(),"Time_diff"].dt.total_seconds())

    gdb_segments_atu["Time_diff_s"] = abs(gdb_segments_atu["dt_dt"].diff(1).dt.total_seconds())
    gdb_segments_atu["I_POINT"] = gdb_segments_atu["geometry"].shift(1)
    gdb_segments_atu["I_NODE"] = gdb_segments_atu["NODE"].shift(1)

    gdb_segments_atu["Point_lst"] = list(zip(gdb_segments_atu["I_POINT"], gdb_segments_atu["geometry"]))
    gdb_segments_atu["Line"] = gdb_segments_atu.loc[~gdb_segments_atu["I_NODE"].isnull(),"Point_lst"].apply(LineString)
    gdb_segments_atu["EM_ID"] = gdb_segments_atu.loc[~gdb_segments_atu["I_NODE"].isnull()].apply(lambda row: str(row["I_NODE"].astype('int64'))+"-"+str(row["NODE"].astype('int64')),axis=1)
    gdb_segments_atu["Line_len"] = gdb_segments_atu.loc[~gdb_segments_atu["I_NODE"].isnull(),"Line"].transform(trip_len)
    #gdb_segments_atu["Avg_speed"] = gdb_segments_atu.apply(lambda row: row["Line_len"]*3.6/row["Time_diff_s"] if ((row["Line_len"]>0)&(gdb_segments_atu["Line_len"]>0)) else row["speed"], axis=1)

    #gdb_segments_atu["Avg_speed"] = gdb_segments_atu["speed"]
    gdb_segments_atu["Avg_speed"] = gdb_segments_atu["speed"].apply(lambda x: x if x<160 else 0)
    gdb_segments_atu.loc[(gdb_segments_atu["Line_len"]>0)&(gdb_segments_atu["Time_diff_s"]>0),"Avg_speed"] = gdb_segments_atu.loc[(gdb_segments_atu["Line_len"]>0)&(gdb_segments_atu["Time_diff_s"]>0)].apply(lambda row: row["Line_len"]*3.6/row["Time_diff_s"], axis=1)
    #gdb_segments_atu["Avg_speed"] = gdb_segments_atu.loc[(gdb_segments_atu["Line_len"].isnull())|(gdb_segments_atu["Line_len"]==0)|(gdb_segments_atu["Line_len"].isnull()),"speed"]
    #gdb_segments_atu["Speed"] = gdb_segments_atu.apply(lambda row: row["Line_len"]*3.6/row["Time_diff_s"], axis=1)


    df_links = pd.concat([df_links,gdb_segments_atu], join='inner', ignore_index=True)
    #print(df_links.head(1000))
    
    
#df_links.to_csv(file_out_df_lnk, index=False)

#df_links = pd.read_csv(file_out_df_lnk)
df_links['dt_dt'] = pd.to_datetime(gdb_GPSmm['dt_dt'], infer_datetime_format=True)
df_links['EM_ID'] = df_links['EM_ID'].str.replace(".0-","-")
#print(df_links.head())
#input("df links")


###########################################

veh_cat = {"all":["DB-114624",
        "DB-133063",
        "DB-142761",
        "DB-143502",
        "DB-146107",
        "DB-146334",
        "DB-155884",
        "DB-16",
        "DB-160829",
        "DB-162179",
        "DB-162182",
        "DB-175823",
        "DB-176355",
        "DB-181285",
        "DB-187281",
        "DB-225277",
        "DB-225278",
        "DB-229954",
        "DB-273076",
        "DB-8.",
        "DB-",
        "DB-273077",
        "DB-273078",
        "DB-285406",
        "DB-285434",
        "DB-313240",
        "DB-313241",
        "DB-314095",
        "DB-328077",
        "DB-55824",
        "DB-63365",
        "DB-84537",
        "DB-88175",
        "DB-88640",
        "DB-94805",
        "DB-95104",
        "DB-95158",
        "DB-98644",
		"DB-137223",
        "DB-160119",
		"DB-256399",
        "DB-293067",
        "DB-67958",
        "DB-206950",
        "DB-206120",
        "DB-207713",
        "DB-204778",
        "DB-206632",
        "DB-208245",
        "DB-288620",
        "DB-20106",
        "DB-173421",
        "DB-321830",
        "DB-302671",
        "DB-236063",
        "DB-277789",
        "DB-321831",
        "DB-321835",
        "DB-235370",
        "DB-45804",
        "DB-46076",
        "DB-329460"],
    "HGV_ST":["DB-114624",
        "DB-133063",
        "DB-142761",
        "DB-143502",
        "DB-146107",
        "DB-146334",
        "DB-155884",
        "DB-16",
        "DB-160829",
        "DB-162179",
        "DB-162182",
        "DB-175823",
        "DB-176355",
        "DB-181285",
        "DB-187281",
        "DB-225277",
        "DB-225278",
        "DB-229954",
        "DB-273076",
        "DB-8.",
        "DB-",
        "DB-273077",
        "DB-273078",
        "DB-285406",
        "DB-285434",
        "DB-313240",
        "DB-313241",
        "DB-314095",
        "DB-328077",
        "DB-55824",
        "DB-63365",
        "DB-84537",
        "DB-88175",
        "DB-88640",
        "DB-94805",
        "DB-95104",
        "DB-95158",
        "DB-98644"],
"HGV_SU":["DB-137223",
        "DB-160119"],
"LGV":["DB-256399",
        "DB-293067",
        "DB-67958",
        "DB-206950",
        "DB-206120",
        "DB-207713",
        "DB-204778",
        "DB-206632",
        "DB-208245",
        "DB-288620",
        "DB-20106",
        "DB-173421",
        "DB-321830",
        "DB-302671",
        "DB-236063",
        "DB-277789",
        "DB-321831",
        "DB-321835",
        "DB-235370",
        "DB-45804",
        "DB-46076",
        "DB-329460"]}

periods = [ [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23],
            [7,8,9],
            [12,13,14],
            [17,18,19],
            [20,21,22,23,0,1,2,3,4,5,6] ]

veic_class = ["all","LGV","HGV_SU","HGV_ST"]

df_links["VEHICLE_ID"] = df_links["TRIP_ID"].str.split("_", n=1, expand=True)[0].replace("'","")

for period in range(len(periods)):
    for veh in veic_class:
        prefix = veh+"-"+str(period)
        print(prefix)

        df_links_period = df_links.loc[(df_links["dt_dt"].dt.dayofweek.isin([0,1,2,3,6])) & (df_links["dt_dt"].dt.hour.isin(periods[period])) & (df_links["VEHICLE_ID"].isin(veh_cat[veh]))]
        print("Size of final database: ", len(df_links_period))
        #Aggregate in on link per line
        if   prefix == "all-0":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips00  = ('Avg_speed','count'), 
                                                                        spdMin00    = ('Avg_speed','min'),
                                                                        spdMax00    = ('Avg_speed','max'),
                                                                        SpdAvg00 = ('Avg_speed','mean'),
                                                                        SpdSD00     = ('Avg_speed','std'))
        elif   prefix == "all-1":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips01  = ('Avg_speed','count'), 
                                                                        spdMin01    = ('Avg_speed','min'),
                                                                        spdMax01    = ('Avg_speed','max'),
                                                                        SpdAvg01 = ('Avg_speed','mean'),
                                                                        SpdSD01     = ('Avg_speed','std'))
        elif   prefix == "all-2":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips02  = ('Avg_speed','count'), 
                                                                        spdMin02    = ('Avg_speed','min'),
                                                                        spdMax02    = ('Avg_speed','max'),
                                                                        SpdAvg02 = ('Avg_speed','mean'),
                                                                        SpdSD02     = ('Avg_speed','std'))
        elif   prefix == "all-3":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips03  = ('Avg_speed','count'), 
                                                                        spdMin03    = ('Avg_speed','min'),
                                                                        spdMax03    = ('Avg_speed','max'),
                                                                        SpdAvg03 = ('Avg_speed','mean'),
                                                                        SpdSD03     = ('Avg_speed','std'))
        elif   prefix == "all-4":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips04  = ('Avg_speed','count'), 
                                                                        spdMin04    = ('Avg_speed','min'),
                                                                        spdMax04    = ('Avg_speed','max'),
                                                                        SpdAvg04 = ('Avg_speed','mean'),
                                                                        SpdSD04     = ('Avg_speed','std'))
        elif   prefix == "LGV-0":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips10  = ('Avg_speed','count'), 
                                                                        spdMin10    = ('Avg_speed','min'),
                                                                        spdMax10    = ('Avg_speed','max'),
                                                                        SpdAvg10 = ('Avg_speed','mean'),
                                                                        SpdSD10     = ('Avg_speed','std'))
        elif prefix == "LGV-1":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips11  = ('Avg_speed','count'), 
                                                                        spdMin11    = ('Avg_speed','min'),
                                                                        spdMax11    = ('Avg_speed','max'),
                                                                        SpdAvg11 = ('Avg_speed','mean'),
                                                                        SpdSD11     = ('Avg_speed','std'))
        elif prefix == "LGV-2":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips12  = ('Avg_speed','count'), 
                                                                        spdMin12    = ('Avg_speed','min'),
                                                                        spdMax12    = ('Avg_speed','max'),
                                                                        SpdAvg12 = ('Avg_speed','mean'),
                                                                        SpdSD12     = ('Avg_speed','std'))
        elif prefix == "LGV-3":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips13  = ('Avg_speed','count'), 
                                                                        spdMin13    = ('Avg_speed','min'),
                                                                        spdMax13    = ('Avg_speed','max'),
                                                                        SpdAvg13 = ('Avg_speed','mean'),
                                                                        SpdSD13     = ('Avg_speed','std'))
        elif prefix == "LGV-4":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips14  = ('Avg_speed','count'), 
                                                                        spdMin14    = ('Avg_speed','min'),
                                                                        spdMax14    = ('Avg_speed','max'),
                                                                        SpdAvg14 = ('Avg_speed','mean'),
                                                                        SpdSD14     = ('Avg_speed','std'))
        elif prefix == "HGV_SU-0":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips20  = ('Avg_speed','count'), 
                                                                        spdMin20    = ('Avg_speed','min'),
                                                                        spdMax20    = ('Avg_speed','max'),
                                                                        SpdAvg20 = ('Avg_speed','mean'),
                                                                        SpdSD20     = ('Avg_speed','std'))
        elif prefix == "HGV_SU-1":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips21  = ('Avg_speed','count'), 
                                                                        spdMin21    = ('Avg_speed','min'),
                                                                        spdMax21    = ('Avg_speed','max'),
                                                                        SpdAvg21 = ('Avg_speed','mean'),
                                                                        SpdSD21     = ('Avg_speed','std'))
        elif prefix == "HGV_SU-2":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips22  = ('Avg_speed','count'), 
                                                                        spdMin22    = ('Avg_speed','min'),
                                                                        spdMax22    = ('Avg_speed','max'),
                                                                        SpdAvg22 = ('Avg_speed','mean'),
                                                                        SpdSD22     = ('Avg_speed','std'))
        elif prefix == "HGV_SU-3":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips23  = ('Avg_speed','count'), 
                                                                        spdMin23    = ('Avg_speed','min'),
                                                                        spdMax23    = ('Avg_speed','max'),
                                                                        SpdAvg23 = ('Avg_speed','mean'),
                                                                        SpdSD23     = ('Avg_speed','std'))
        elif prefix == "HGV_SU-4":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips24  = ('Avg_speed','count'), 
                                                                        spdMin24    = ('Avg_speed','min'),
                                                                        spdMax24    = ('Avg_speed','max'),
                                                                        SpdAvg24 = ('Avg_speed','mean'),
                                                                        SpdSD24     = ('Avg_speed','std'))
        elif prefix == "HGV_ST-0":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips30  = ('Avg_speed','count'), 
                                                                        spdMin30    = ('Avg_speed','min'),
                                                                        spdMax30    = ('Avg_speed','max'),
                                                                        SpdAvg30 = ('Avg_speed','mean'),
                                                                        SpdSD30     = ('Avg_speed','std'))
        elif prefix == "HGV_ST-1":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips31  = ('Avg_speed','count'), 
                                                                        spdMin31    = ('Avg_speed','min'),
                                                                        spdMax31    = ('Avg_speed','max'),
                                                                        SpdAvg31 = ('Avg_speed','mean'),
                                                                        SpdSD31     = ('Avg_speed','std'))
        elif prefix == "HGV_ST-2":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips32  = ('Avg_speed','count'), 
                                                                        spdMin32    = ('Avg_speed','min'),
                                                                        spdMax32    = ('Avg_speed','max'),
                                                                        SpdAvg32 = ('Avg_speed','mean'),
                                                                        SpdSD32     = ('Avg_speed','std'))
        elif prefix == "HGV_ST-3":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips33  = ('Avg_speed','count'), 
                                                                        spdMin33    = ('Avg_speed','min'),
                                                                        spdMax33    = ('Avg_speed','max'),
                                                                        SpdAvg33 = ('Avg_speed','mean'),
                                                                        SpdSD33     = ('Avg_speed','std'))
        elif prefix == "HGV_ST-4":
            df_link_agg = df_links_period.groupby('EM_ID', as_index=False).agg( NumTrips34  = ('Avg_speed','count'), 
                                                                        spdMin34    = ('Avg_speed','min'),
                                                                        spdMax34    = ('Avg_speed','max'),
                                                                        SpdAvg34 = ('Avg_speed','mean'),
                                                                        SpdSD34     = ('Avg_speed','std'))

        #Update original dataframe
        gdb_network = gdb_network.merge(df_link_agg, how='left', on='EM_ID')

print("Save result shapefile")
gdb_network.to_csv(file_out_networkCSV, index=False)
gdb_network.to_file(driver='ESRI Shapefile', filename=file_out_network)
print("Total running time: ", str(time.time()-start_time), " s")
    
