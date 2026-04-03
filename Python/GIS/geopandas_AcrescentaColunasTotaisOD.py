'''Script que le os arquivos csv do PNL2050 com as ODs dos produtos e acrescenta as colunas com os totais de origem e destino no arquivo SHP dos municipios
    Feito originalmente para o projeto BIDS02'''

import pandas as pd
import geopandas as gpd
from glob import glob 
from tqdm import tqdm
import os

ano=2050 #2025,2030,2035,2040,2050
cenario="_referencia"

folder_matrizes = r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\LEV_DADOS\PNL2050\PIT\Matrizes_cenarios_referencia"
folder_shapes = r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\TEC\Shapefiles"

shape_in = folder_shapes + r"\BR_Municipios_2023.shp"
shape_out = folder_shapes + r"\BR_Municipios_com_MatrizesPNL" + str(ano) + cenario + ".gpkg"

df_shape_in = gpd.read_file(shape_in)

arquivos = arquivos = glob(folder_matrizes+'/**/*.csv',recursive=True)
if ano:
    arquivos = [arq for arq in arquivos if str(ano) in os.path.basename(arq)]
arquivos.sort()

tqdm_files=tqdm(arquivos)
for arq in tqdm_files:
    nome_coluna = arq.replace(folder_matrizes,'').replace("base_dados_","").replace(cenario,"").replace(".csv","").replace(" ","_").replace("\\","_")
    tqdm_files.set_description(f'file {nome_coluna}')

    df_matriz = pd.read_csv(arq, sep=",",encoding='utf-8', dtype={"mun_origem": str, "mun_destino": str})

    df_matriz_tot_ori = df_matriz.groupby(["mun_origem"]).sum().reset_index()
    df_matriz_tot_des = df_matriz.groupby(["mun_destino"]).sum().reset_index()

    df_shape_in = df_shape_in.merge(df_matriz_tot_ori[["mun_origem","toneladas"]], how="left", left_on="CD_MUN", right_on="mun_origem", suffixes=(None,None))
    df_shape_in = df_shape_in.rename(columns={'toneladas': nome_coluna+"_ori"}).drop(columns=["mun_origem"])
    df_shape_in = df_shape_in.merge(df_matriz_tot_des[["mun_destino","toneladas"]], how="left", left_on="CD_MUN", right_on="mun_destino", suffixes=(None,None))
    df_shape_in = df_shape_in.rename(columns={'toneladas': nome_coluna+"_des"}).drop(columns=["mun_destino"])

df_shape_in.to_file(shape_out, driver="GPKG", index=False)