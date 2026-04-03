''' From database, generate one excel file for each vehicle ID containing raw data and trip data (with map match coordinates). 
    Those files were snet to the client and made part of the GIS Database.
'''

import pandas as pd
import geopandas as gpd
from tqdm import tqdm


file_in_raw = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Final\TTS_RawDB.csv"
file_in_data = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_Routes_sai_v1.csv"
trucktype = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TruckTypes.csv"
output_folder = "D:/DATA/TTC Engenharia/ET - Equipe - General/QFMP_01/TEC/Surveys/TTS/Final/"

df_raw = pd.read_csv(file_in_raw)
df_data = pd.read_csv(file_in_data)
df_tt = pd.read_csv(trucktype, delimiter=";")

df_data = df_data.rename(columns={"ID":"Vehicle_ID", "id2":"Trip_ID", "trip":"Trip_sequence", "dt":"Timestamp", "latitudeMM":"Adjusted_latitude", "longitudeMM":"Adjusted_longitude"})
conta = pd.DataFrame({'Nrecords':df_raw.groupby(['Vehicle_ID'])['Vehicle_ID'].count()}).reset_index()
min_date = df_raw.groupby(['Vehicle_ID'])['Timestamp'].min()
tqdm_veh=tqdm(conta['Vehicle_ID'])

for veh in tqdm_veh:
    tqdm_veh.set_description(f'vehicle {veh}')
    arqname = output_folder+veh+'.xlsx'
    d_header = {"Vehicle_ID":[veh], "Vehicle_Class":[df_tt.loc[df_tt["Vehicle_ID"]==veh]["Type_of_Truck"].values[0]], "Start_Date":[min_date.loc[veh]]}
    #print(ee)
    df_header = pd.DataFrame(d_header)

    with pd.ExcelWriter(arqname) as writer:
        df_header.to_excel(writer, sheet_name='Header', index=False)
        df_raw_1 = df_raw.loc[df_raw["Vehicle_ID"]==veh]
        if df_raw_1.shape[0] <= 1048570:
            df_raw_1.to_excel(writer, sheet_name='Raw', index=False)
        else:
            df_raw_1.iloc[:1048570,:].to_excel(writer, sheet_name='Raw1_2', index=False)
            df_raw_1.iloc[1048570:,:].to_excel(writer, sheet_name='Raw2_2', index=False)
            #df_raw.loc[df_raw["Vehicle_ID"]==veh].to_excel(writer, sheet_name='Raw', index=False)
        df_data_1 = df_data.loc[df_data["Vehicle_ID"]==veh]
        if df_raw_1.shape[0] <= 1048570:
            df_data_1.to_excel(writer, sheet_name='Data', index=False)
        else:
            df_data_1.iloc[:1048570,:].to_excel(writer, sheet_name='Data', index=False)
            df_data_1.iloc[1048570:,:].to_excel(writer, sheet_name='Data', index=False)

