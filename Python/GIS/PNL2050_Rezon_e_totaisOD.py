'''Script que le os arquivos csv do PNL2050 com as ODs dos produtos, rezoneia para 1000 clusters no Brasil e gera arquivo Excel com os totais de origem e destino
    Feito originalmente para o projeto BIDS02'''

import pandas as pd
import numpy as np
from glob import glob 
from tqdm import tqdm
import os

ano=2025,2030,2035,2040,2050
cenario="_referencia"

anos=(2025,2030,2035,2040,2050)
file_in_rezon = r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\Compartilhado\zoneamento_ftl\Rezon_MunXcl1000.csv"
folder_matrizes = r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\Compartilhado\Levatamento de Dados\PNL2050\PIT\Matrizes_cenarios_referencia"
fileout_excel = r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\Compartilhado\Levatamento de Dados\PNL2050\PIT\Matrizes_cenarios_referencia\Totais_rezoneados_semDutoviario.xlsx"

df_rezon = pd.read_csv(file_in_rezon, sep=";",dtype={"CodigoMuni": str, "CL1000": int}) #.set_index("CodigoMuni")

df_result = pd.DataFrame({'coluna_CL1000':np.arange(1,1020)})

arquivos = arquivos = glob(folder_matrizes+'/*.csv',recursive=True)
#arquivos = [r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\Compartilhado\Levatamento de Dados\PNL2050\PIT\Matrizes_cenarios_referencia\base_dados_Obras de ferro fundido_2050_referencia.csv"]

tqdm_files=tqdm(arquivos)
for arq in tqdm_files:
    nome_coluna = arq.replace(folder_matrizes,'')[1:].replace("base_dados_","").replace(cenario,"").replace(".csv","").replace(" ","_").replace("\\","_")
    tqdm_files.set_description(f'file {nome_coluna}')

    df_matriz = pd.read_csv(arq, sep=",",encoding='utf-8', dtype={"mun_origem": str, "mun_destino": str})
    df_matriz = df_matriz[df_matriz["d_fluxo_dutoviario"]==0]   #desconsidera fluxos dutoviarios

    df_matriz = df_matriz.merge(df_rezon, how="left", left_on="mun_origem", right_on="CodigoMuni")
    df_matriz = df_matriz.rename(columns={'CL1000': 'CL1000_ORI'}).drop(columns=["CodigoMuni"])
    df_matriz = df_matriz.merge(df_rezon, how="left", left_on="mun_destino", right_on="CodigoMuni")
    df_matriz = df_matriz.rename(columns={'CL1000': 'CL1000_DES'}).drop(columns=["CodigoMuni"])

    #print(df_matriz.head())
    df_matriz_tot_ori = df_matriz.groupby(["CL1000_ORI"]).sum().reset_index()
    df_matriz_tot_des = df_matriz.groupby(["CL1000_DES"]).sum().reset_index()

    df_result = df_result.merge(df_matriz_tot_ori[["CL1000_ORI","toneladas"]], how="left", left_on="coluna_CL1000", right_on="CL1000_ORI", suffixes=(None,None))
    df_result = df_result.rename(columns={'toneladas': nome_coluna+"_ori"}).drop(columns=["CL1000_ORI"])
    df_result = df_result.merge(df_matriz_tot_des[["CL1000_DES","toneladas"]], how="left", left_on="coluna_CL1000", right_on="CL1000_DES", suffixes=(None,None))
    df_result = df_result.rename(columns={'toneladas': nome_coluna+"_des"}).drop(columns=["CL1000_DES"])

#print(df_result.tail())
df_result.fillna(0).to_excel(fileout_excel, index=False)
