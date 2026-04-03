# Nas pesquisa de Pedestre e ciclista foi pedido para que o entrevistado apontasse no mapa até 3 locais com problemas
# Este script duplica (ou triplica) os registros com 2 ou 3 locais apontados, e georreferencia a geometria (ponto) com as respectivas coordenadas

import pandas as pd
import geopandas as gpd

file_in = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\PROD\RELATORIO\2.6 Survey Data Analysis\Rev2\SurveyDatabases\PCI_Pedestrian-DB_and_Analysis.xlsx"
file_out = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\PROD\RELATORIO\2.6 Survey Data Analysis\Rev2\SurveyDatabases\PCI_PedestrianRiskyLocations.shp"

df_xls = pd.read_excel(file_in,sheet_name="Main",header=0)
print(df_xls.columns)

df_1 = df_xls.dropna(subset=["Q16_1"])
df_2 = df_xls.dropna(subset=["Q16_3"])
df_3 = df_xls.dropna(subset=["Q16_5"])

df_1=df_1.assign(y = df_1["Q16_1"])
df_1=df_1.assign(x = df_1["Q16_2"])

df_2=df_2.assign(y = df_2["Q16_3"])
df_2=df_2.assign(x = df_2["Q16_4"])

df_3=df_3.assign(y = df_3["Q16_5"])
df_3=df_3.assign(x = df_3["Q16_6"])

df_final = pd.concat([df_1,df_2,df_3])

gdf = gpd.GeoDataFrame(
    df_final, geometry=gpd.points_from_xy(df_final.x, df_final.y))

gdf.to_file(file_out)