'''Confronta as bases de veiculos da OD e do site, e busca os precos'''
import pandas as pd
import unicodedata

pd.options.display.max_columns = None
pd.options.display.float_format = '{:.15f}'.format

def tira_acentos(string: str) -> str:
    normalized = unicodedata.normalize('NFD', string)
    return ''.join([l for l in normalized if not unicodedata.combining(l)])

df_OD = pd.read_csv(r"D:\DATA\OneDrive\Git\Python\Web\TabelaFipe\Versao2023\db_od_EPR3.csv")
df_Site = pd.read_csv(r'D:\DATA\OneDrive\Git\Python\Web\TabelaFipe\Versao2023\estrutura_site_anos_EPR.csv')

#faz uma copia de seguranca do df da OD para manter os nomes antes das alteracoes
df_OD_orig = df_OD.copy()

df_Site['MARCA'] = df_Site['MARCA'].str.upper().apply(tira_acentos)
df_Site['MODELO'] = df_Site['MODELO'].str.upper().apply(tira_acentos).replace(' ','-', regex=True)
df_Site['ANO'] = df_Site['ANO'].str[:4].replace('Zero', '2024').astype(int)
df_OD['MARCA'] = df_OD['MARCA'].str.upper().apply(tira_acentos).replace(' ','-', regex=True)
df_OD['MODELO'] = df_OD['MODELO'].str.upper().apply(tira_acentos).replace(' ','-', regex=True)
df_OD['ANO'] = df_OD['ANO'].replace('ANTERIOR A 1993', '1993').astype(int)


for index,row in df_OD.iterrows():
    if not index%100:
        print(index)
    df_Site_busca_idx = (df_Site["MARCA"]==row["MARCA"]) & (df_Site["MODELO"].str.contains(row["MODELO"])) & (df_Site["ANO"]==row["ANO"])
    if not any(df_Site_busca_idx):   # se caso nao achou nenhuma correspondencia, tenta sem o ano (usa o ano mais proximo do procurado)
        df_Site_busca_idx = (df_Site["MARCA"]==row["MARCA"]) & (df_Site["MODELO"].str.contains(row["MODELO"])) #& (df_Site["ANO"]==row["ANO"])  
        df_Site_busca = df_Site[df_Site_busca_idx]
        df_Site_busca = df_Site_busca.iloc[(df_Site_busca["ANO"] - row["ANO"]).abs().argsort()[:1]]
    else:
        df_Site_busca = df_Site[df_Site_busca_idx]
    
    if len(df_Site_busca):
        df_OD.loc[index,"VALOR"] = df_Site_busca["VALOR_N"].mean()
    #print( df_Site_busca.head(10))
    #input("Press any key to continue")

    
''' comecei a fazer um algoritmo mais elegante que o iterrows acima, mas nao terminei
#procura por Marca,Modelo,Ano.
df_OD_MMA = pd.merge(df_OD, df_Site, how='inner', on=['MARCA','MODELO','ANO'])
df_sobra1 = df_OD[~df_OD.index.isin(df_OD_MMA.index.unique())]
#print("SOBRA", df_sobra1.head(20))

#Se nao achou, procura por Marca, contains(Modelo), Ano nos registros que sobraram
if len(df_sobra1):
    df_sobra1["MODELOPARCIAL"] = df_sobra1["MODELO"].apply(lambda nome: df_Site[df_Site['MODELO'].str.contains(nome)])
    #print("MMA", df_OD_MMA.head(20))
    print("SOBRA", df_sobra1.head(20))


#Se nao achou, procura por Marca,Modelo nos registros que sobraram
#df_OD_MM = pd.merge(df_OD, df_Site, how='inner', on=['MARCA','MODELO','ANO'])
'''
df_OD_orig["VALOR"] = df_OD["VALOR"]
#print(df_OD.head(50))
#df_OD.to_csv(r'D:\DATA\OneDrive\Git\Python\Web\TabelaFipe\Versao2023\estrutura_site_final_EPR3.csv',index=False)
df_OD_orig.to_csv(r'D:\DATA\OneDrive\Git\Python\Web\TabelaFipe\Versao2023\estrutura_site_final_EPR3.csv',index=False)
