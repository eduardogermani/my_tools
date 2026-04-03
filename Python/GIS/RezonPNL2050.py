'''Rezoneia matrizes de produtos do PNL2050
Originalmente esta como Cod_mun IBGE, e transformei para sequencial que esta no dicionario'''

import pandas as pd
from glob import glob 
from tqdm import tqdm
import unicodedata
import os

def tira_acentos(string: str) -> str:
    normalized = unicodedata.normalize('NFD', string)
    return ''.join([l for l in normalized if not unicodedata.combining(l)])

anos=(2025,2030,2035,2040,2050)
file_in_rezon = r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\TEC\Shapefiles\Rezon.csv"
folder_matrizes = r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\LEV_DADOS\PNL2050\PIT\Matrizes_cenarios_referencia"
#file_in_matriz = r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\LEV_DADOS\PNL2050\PIT\MatrizesPorProduto\base_dados_Acucar_v08.csv"

for ano in anos:
    file_out_matrizes_emme = folder_matrizes + r"\matrizesEmme" + str(ano) + ".in"
    df_rezon = pd.read_csv(file_in_rezon, sep=";").set_index("COD_MUN")
    arquivos = arquivos = glob(folder_matrizes+'/**/*.csv',recursive=True)
    if ano:
        arquivos = [arq for arq in arquivos if str(ano) in os.path.basename(arq)]
    arquivos.sort()

    cnt=1
    with open(file_out_matrizes_emme, "w") as arqsaida:
        arqsaida.write("t matrices\n")
        tqdm_files=tqdm(arquivos)
        for arq in tqdm_files:
            arq_short = arq.replace(folder_matrizes,'')
            tqdm_files.set_description(f'file {arq_short}')

            id = tira_acentos(os.path.basename(arq).split(".")[0])

            df_matriz = pd.read_csv(arq, sep=",",encoding='utf-8')
            df_matriz = df_matriz.merge(df_rezon[["CENTROIDE"]], how="left", left_on="mun_origem", right_on="COD_MUN", suffixes=(None,"_ORI"))
            df_matriz = df_matriz.rename(columns={'CENTROIDE': 'CENTROIDE_ORI'})
            df_matriz = df_matriz.merge(df_rezon[["CENTROIDE"]], how="left", left_on="mun_destino", right_on="COD_MUN", suffixes=(None,"_DES"))
            df_matriz = df_matriz.rename(columns={'CENTROIDE': 'CENTROIDE_DES'})


            #elimina cargas transportadas por dutos
            df_matriz = df_matriz.loc[df_matriz["d_fluxo_dutoviario"]==0]
            #evita notacao de engenharia para numeros muito pequenos
            df_matriz["toneladas"] = df_matriz["toneladas"].round(4)

            produto = df_matriz.iloc[0,2]
            arqsaida.write("a mf"+str(cnt)+" mf"+str(cnt)+" 0 '"+id+"'\n")
            for id, row in df_matriz.iterrows():
                try:
                    arqsaida.write(" "+str(int(row["CENTROIDE_ORI"]))+" "+str(int(row["CENTROIDE_DES"]))+" "+str(row["toneladas"])+"\n")
                except:
                    print(row)
            cnt+=1