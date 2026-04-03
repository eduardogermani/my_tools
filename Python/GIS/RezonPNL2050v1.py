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

def encontrar_chave_parcial(dicionario, sequencia):
  """
  Encontra a primeira chave em um dicionário que contém uma determinada sequência.

  Args:
    dicionario: O dicionário a ser pesquisado.
    sequencia: A sequência de caracteres a ser encontrada.

  Returns:
    A chave que contém a sequência, ou None se não for encontrada.
  """
  for chave in dicionario:
    #if sequencia in chave:
    if chave in sequencia:
      return dicionario[chave]
  return None

anos=(2025,2030,2035,2040,2050)
anos=[2045]
grupos=('GSA','GSM','OGSM','GL','CGC','CGNC')
file_in_rezon = r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\Compartilhado\TEC\Shapefiles\Rezon.csv"
folder_matrizes = r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\Compartilhado\Levatamento de Dados\PNL2050\PIT\Matrizes_cenarios_referencia"
#file_in_matriz = r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\LEV_DADOS\PNL2050\PIT\MatrizesPorProduto\base_dados_Acucar_v08.csv"

d_grupo_carga={"base_dados_Alimentos industrializados":"CGC",
"base_dados_Bebidas":"CGC",
"base_dados_Cargas especiais":"CGC",
"base_dados_Carnes":"CGC",
"base_dados_Eletrônicos":"CGC",
"base_dados_Embalagens plásticas, botijões para gás, pallets de madeira e garrafas de vidro":"CGC",
"base_dados_Frutas e verduras":"CGC",
"base_dados_Inseticidas, fungicidas e herbicidas":"CGC",
"base_dados_Laticínios":"CGC",
"base_dados_Máquinas, aparelhos e materiais elétricos":"CGC",
"base_dados_Medicamentos":"CGC",
"base_dados_Outras CGC":"CGC",
"base_dados_Papel e celulose":"CGC",
"base_dados_Petroquímicos sólidos":"CGC",
"base_dados_Plásticos e suas obras":"CGC",
"base_dados_Pneus, componentes e acessórios de automóveis":"CGC",
"base_dados_Produtos de higiene e limpeza":"CGC",
"base_dados_Produtos químicos":"CGC",
"base_dados_Ração animal":"CGC",
"base_dados_Vestuário":"CGC",
"base_dados_Animais vivos":"CGNC",
"base_dados_Madeira e carvão":"CGNC",
"base_dados_Obras de ferro fundido":"CGNC",
"base_dados_Outras CGNC":"CGNC",
"base_dados_Produtos siderúrgicos":"CGNC",
"base_dados_Veículos automotivos":"CGNC",
"base_dados_Biocombustíveis":"GL",
"base_dados_Combustíveis derivados do petróleo":"GL",
"base_dados_GLP":"GL",
"base_dados_Óleo bruto":"GL",
"base_dados_Açúcar":"GSA",
"base_dados_Arroz":"GSA",
"base_dados_Café, chá, mate e especiarias":"GSA",
"base_dados_Farelo de soja":"GSA",
"base_dados_Milho":"GSA",
"base_dados_Soja":"GSA",
"base_dados_Trigo":"GSA",
"base_dados_Carvão mineral":"GSM",
"base_dados_Cimento":"GSM",
"base_dados_Minério de ferro":"GSM",
"base_dados_Outros GSM":"GSM",
"base_dados_Sal":"GSM",
"base_dados_Adubos e fertilizantes":"OGSM"}

d_grupo_carga={tira_acentos(k):v for k,v in d_grupo_carga.items()}   #tira acentos dos nomes de produtos

for ano in anos:
    file_out_matrizes_emme = folder_matrizes + r"\matrizesEmme" + str(ano) + ".in"
    df_rezon = pd.read_csv(file_in_rezon, sep=";").set_index("COD_MUN")
    arquivos = arquivos = glob(folder_matrizes+'/**/*.csv',recursive=True)
    if ano:
        arquivos = [arq for arq in arquivos if str(ano) in os.path.basename(arq)]
    arquivos.sort()

    #cria df para cada grupo
    d_dfgrupos = {}
    for grupo in grupos:
        d_dfgrupos[grupo] = pd.DataFrame(columns={"CENTROIDE_ORI":int,"CENTROIDE_DES":int,"toneladas":float})

    cnt=1
    with open(file_out_matrizes_emme, "w") as arqsaida:
        arqsaida.write("t matrices\n")
        tqdm_files=tqdm(arquivos)
        for arq in tqdm_files:
            arq_short = arq.replace(folder_matrizes,'')
            tqdm_files.set_description(f'file {arq_short}')

            id = tira_acentos(os.path.basename(arq).split(".")[0])
            grupo = encontrar_chave_parcial(d_grupo_carga, id)
            if not grupo:
                print(f"grupo nao encontrado para {id}")

            df_matriz = pd.read_csv(arq, sep=",",encoding='utf-8')
            df_matriz = df_matriz.merge(df_rezon[["CENTROIDE"]], how="left", left_on="mun_origem", right_on="COD_MUN", suffixes=(None,"_ORI"))
            df_matriz = df_matriz.rename(columns={'CENTROIDE': 'CENTROIDE_ORI'})
            df_matriz = df_matriz.merge(df_rezon[["CENTROIDE"]], how="left", left_on="mun_destino", right_on="COD_MUN", suffixes=(None,"_DES"))
            df_matriz = df_matriz.rename(columns={'CENTROIDE': 'CENTROIDE_DES'})


            #elimina cargas transportadas por dutos
            df_matriz = df_matriz.loc[df_matriz["d_fluxo_dutoviario"]==0]
            #evita notacao de engenharia para numeros muito pequenos
            df_matriz["toneladas"] = df_matriz["toneladas"].round(4)

            #acumula cargas por grupo
            d_dfgrupos[grupo] = d_dfgrupos[grupo].merge(df_matriz[['CENTROIDE_ORI', 'CENTROIDE_DES','toneladas']], on=['CENTROIDE_ORI', 'CENTROIDE_DES'], how='outer', suffixes=('_df1','_df2'))
            #print(d_dfgrupos[grupo].head())
            d_dfgrupos[grupo]['toneladas_df1'] = d_dfgrupos[grupo]['toneladas_df1'].astype(float).fillna(0)
            d_dfgrupos[grupo]['toneladas_df2'] = d_dfgrupos[grupo]['toneladas_df2'].astype(float).fillna(0)
            # Somando os valores
            d_dfgrupos[grupo]['toneladas'] = d_dfgrupos[grupo]['toneladas_df1'] + d_dfgrupos[grupo]['toneladas_df2']
            #print(d_dfgrupos[grupo].head())
            d_dfgrupos[grupo] = d_dfgrupos[grupo].drop(columns=['toneladas_df1','toneladas_df2'])
            #print(d_dfgrupos[grupo].head())
            #produto = df_matriz.iloc[0,2]
            arqsaida.write("a mf"+str(cnt)+" mf"+str(cnt)+" 0 '"+id+"'\n")
            for id, row in df_matriz.iterrows():
                try:
                    arqsaida.write(" "+str(int(row["CENTROIDE_ORI"]))+" "+str(int(row["CENTROIDE_DES"]))+" "+str(row["toneladas"])+"\n")
                except:
                    print(row)
            cnt+=1
        for grupo in grupos:
            id = "Total grupo " + grupo
            arqsaida.write("a mf"+str(cnt)+" mf"+str(cnt)+" 0 '"+id+"'\n")
            for id, row in d_dfgrupos[grupo].iterrows():
                try:
                    arqsaida.write(" "+str(int(row["CENTROIDE_ORI"]))+" "+str(int(row["CENTROIDE_DES"]))+" "+str(row["toneladas"])+"\n")
                except:
                    print(row)
            cnt+=1

