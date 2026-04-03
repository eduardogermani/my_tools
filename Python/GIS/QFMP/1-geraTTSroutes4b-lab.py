# leva aprox 56 min pra rodar o banco completo

import pandas as pd
#from tqdm import tqdm
import numpy as np
from datetime import datetime
from shapely import wkt
from shapely.geometry import LineString, Point
from pyproj import Geod

# if => np.where
# case => np.select
#se receber a msg 'A value is trying to be set on a copy of a slice from a DataFrame.' coloque a identificacao de columna pra dentro do loc, mesmo que a coluna seja nova

def trip_len(line):
    line_string = wkt.loads(line)
    geod = Geod(ellps="WGS84")
    return geod.geometry_length(line_string)

def sum_time_diff(col):
    # na somatoria do time_diff_s nao considera o primeiro elemento porque é referente ao tempo do ultimo elemento do bloco anterior.
    return np.sum(col[1:])

start=datetime.now()

dwell_time_s = 5*60 #break trips that dwells more than X seconds
tolerance_s = 5*60 #ignore trips with less than X seconds
tolerance_m = 1000 #ignore trips with less than X meters

file_in = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Final\TTS_RawDB.csv"
file_out = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_Routes_v1c.csv"

print("1-reading CSV file: ")
db_points = pd.read_csv(file_in)

print("done: ",datetime.now()-start)

### retirar esse bloco caso queira que rode tudo
#veh_interesse = ['DB-206950','DB-206120', 'DB-207713', 'DB-204778', 'DB-206632', 'DB-208245']
#db_points = db_points.loc[db_points['Vehicle_ID'].isin(veh_interesse)]
###
print("2-manipulating dataframe: ")

db_points['dt'] = db_points.apply(lambda row: datetime.strptime(row["Timestamp"], '%Y-%m-%d %H:%M:%S'), axis=1)
db_points.drop(["Timestamp", "params"], axis=1, inplace=True)

#corrige problemas com nomes de alguns veiculos
db_points.loc[db_points['Vehicle_ID']=='DB-16','Vehicle_ID'] = 'DB-155884'
db_points.loc[db_points['Vehicle_ID']=='DB-8.','Vehicle_ID'] = 'DB-273076'
db_points.loc[db_points['Vehicle_ID']=='DB-','Vehicle_ID'] = 'DB-273076'

#print(db_points.head())
db_points.sort_values(by=['Vehicle_ID','dt'], ignore_index=True, inplace=True)
print("done: ",datetime.now()-start)

print("3- some more dataframe manipulations: ")
#calcula diferenca de tempo com o registro anterior
db_points['Time_diff'] = db_points.groupby("Vehicle_ID")['dt'].diff(1)
#db_points['Time_diff_s'] = db_points.apply(lambda dt: abs(dt["Time_diff"].total_seconds()), axis=1)
db_points['Time_diff_s'] = abs(db_points["Time_diff"].dt.total_seconds())
db_points.drop(columns=['Time_diff'])
#cria chave de identificacao
db_points['idkey']=db_points['Vehicle_ID']+'='+db_points['latitude'].map(str)+'='+db_points['longitude'].map(str)
print("done: ",datetime.now()-start)
print("4- some more dataframe manipulations: ")
# compute stopped time
db_points['blocks_stopped'] = ((db_points['idkey'] == db_points['idkey'].shift()) | (db_points['Vehicle_ID'] != db_points['Vehicle_ID'].shift())).cumsum()

# identify moving rows with different indexes (stopped rows have same numbers)
db_points['blocks_moving'] = ((db_points['idkey'] != db_points['idkey'].shift()) | (db_points['Vehicle_ID'] != db_points['Vehicle_ID'].shift())).cumsum()
db_points['moving_vehicle'] = db_points.groupby(['Vehicle_ID','blocks_stopped'])['idkey'].transform('count') > 1

db_points.drop(columns=['idkey'])

# block stats
db_points['block_time_stop']=db_points.groupby('blocks_moving')['Time_diff_s'].transform(sum_time_diff)
#db_points['block_time_move']=db_points.groupby('blocks_stopped')['Time_diff_s'].transform(sum_time_diff)
print("done: ",datetime.now()-start)

print("5- computing trip length: ")
#calcula comprimento do percurso 
db_points.loc[db_points['moving_vehicle'], 'Line']= 'Linestring('+db_points['latitude'].shift(1).map(str)+' '+db_points['longitude'].shift(1).map(str)+','+db_points['latitude'].map(str)+' '+db_points['longitude'].map(str)+')'
db_points.loc[db_points['moving_vehicle'], 'Line_len'] = db_points.loc[db_points['moving_vehicle'], 'Line'].apply(trip_len)
#db_points['block_len_move']=db_points.groupby('blocks_stopped')['Line_len'].transform('sum')
db_points.drop(columns=['Line','blocks_moving'])

print("done: ",datetime.now()-start)
print("6- some more dataframe manipulations: ")
# identifica registros que passam no filtro
db_points['stopblock_gt_limit'] = db_points['block_time_stop']>=dwell_time_s

# identifica se entre duas parada longas, a somatoria de deslocamentos (tempo e dist) e' > limite
db_points.loc[(~db_points['stopblock_gt_limit'] & db_points['moving_vehicle']), 'block_long_stop'] = (db_points['stopblock_gt_limit']).cumsum()
db_points['tem_km'] = db_points.groupby('block_long_stop')['Line_len'].transform('sum')
db_points['Time_diff_s_moving'] = db_points['Time_diff_s']*db_points['moving_vehicle']
db_points['tem_min'] = db_points.groupby('block_long_stop')['Time_diff_s_moving'].transform('sum')
db_points.drop(columns=['Line_len','Time_diff_s_moving'])
# flag=1 para movimentos entre paradas longas cuja somatoria passa no filtro
db_points['tem_km_2'] = db_points.groupby('blocks_stopped')['tem_km'].transform('max')
db_points['tem_min_2'] = db_points.groupby('blocks_stopped')['tem_min'].transform('max')
db_points.loc[(db_points['tem_km_2']>=tolerance_m) & (db_points['tem_min_2'] >= tolerance_s), 'block_long_move'] = db_points.groupby('blocks_stopped')['block_long_stop'].transform('max')
db_points.drop(columns=['tem_km','tem_min'])
print("done: ",datetime.now()-start)

# se cada bloco de parada > dwell_time_s, marca o ultimo elemento com flag=1 (o ultimo elemento da parada e' o primeiro do movimento), a nao ser que seja o ultimo registro do veiculo
last_stopblock_element = db_points.groupby('blocks_moving')['dt'].transform(max) == db_points['dt']
last_element_of_vehicle = (db_points['Vehicle_ID'] != db_points['Vehicle_ID'].shift(-1))  #aqui o shift e' -1 mesmo, se for 1 ele indica o primeiro elemento de cada veiculo
stopblock_gt_limit = db_points['block_time_stop']>=dwell_time_s
db_points.loc[(last_stopblock_element & stopblock_gt_limit & ~last_element_of_vehicle),'flag']=1
# se o bloco de parada < dwell_time_s, marca o ultimo elemento com 0 (porque o movimento seguinte deve ser considerado mas nao gera novo # de viagem)
db_points.loc[(last_stopblock_element & ~stopblock_gt_limit & ~last_element_of_vehicle),'flag']=0

#se o primeiro elemento de cada Veiculo estiver em movimento (ou parado < dwell_time_s), atribui flag=1
first_element_of_vehicle = db_points.groupby('Vehicle_ID')['dt'].transform(min) == db_points['dt']
first_moving_element_of_vehicle = db_points.groupby('Vehicle_ID')['moving_vehicle'].cumsum()
#print(first_moving_element_of_vehicle)
db_points.loc[first_moving_element_of_vehicle==1,'flag']=1

#replica o 1o elemento de cada bloco de movimento para o resto do Bloco
db_points['flag']=db_points.groupby('blocks_stopped')['flag'].transform('max')

#numera as viagens (temporariamente)
db_points['Trip_ID'] = (db_points['flag'] != db_points['flag'].shift()).cumsum()
#print(db_points.iloc[5700:5720])

print("7- drop NAs: ")
#Apaga as linhas sem marcacao
db_points = db_points.dropna()
print("done: ",datetime.now()-start)
print("8- enumerate trips: ")

#numera as viagens (em definitivo)
db_points['trip'] = (db_points['block_long_move'] != db_points['block_long_move'].shift()).cumsum()
db_points['Trip_ID'] = db_points.apply(lambda row: row['Vehicle_ID']+'_'+str(row['trip']).zfill(6), axis=1)
print("done: ",datetime.now()-start)

print("9- write output file: ")

db_out = db_points[['Vehicle_ID','Trip_ID','trip','dt','latitude','longitude','altitude','angle','speed']]

db_out.to_csv(file_out, index=None)

print("Script ended after ",datetime.now()-start)