'''Consulta o site www.tabelafipebrasil.com e pega todos as marcas e modelos de automóveis, salva em arquivo texto'''

import requests
import pandas as pd


#A url que você quer acesssar
#url ='https://www.tabelafipebrasil.com/carros/FIAT/modelo/UNO/2001'

url = r'https://www.tabelafipebrasil.com/carros/'
filein_csv= r'D:\DATA\OneDrive\Git\Python\TabelaFipe\Versao2023\estrutura_site_EPR.csv'
fileout_csv= r'D:\DATA\OneDrive\Git\Python\TabelaFipe\Versao2023\estrutura_site_anos_EPR.csv'
#fileout_parquet= r'D:\DATA\Git\Python\TabelaFipe\Versao2023\estrutura_site.parquet'

#Informações para fingir ser um navegador
header = {
  "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.75 Safari/537.36",
  "X-Requested-With": "XMLHttpRequest"
}
dresul={}
cnt = 0
erros=[]

df_modelos = pd.read_csv(filein_csv)

df_anos = pd.DataFrame()

#teste = pd.DataFrame({'COD': ['060001-6'], 'MODELO': ['MARRUA-28-12V-132CV-TDI-DIESEL'], 'MARCA':['AGRALE'] ,'URL':[r'https://www.tabelafipebrasil.com/carros/AGRALE/MARRUA-28-12V-132CV-TDI-DIESEL']})
for index, row in df_modelos.iterrows():
#for index, row in teste.iterrows():
    try:
        print(row['URL'])
        r = requests.get(row['URL'], headers=header)
        dfs = pd.read_html(r.text)  #esta veriável é uma lista que contém um dataframe nno primeiro elemento. Na linha de baixo so fico com o df
        df = pd.DataFrame()
        for j in dfs:
            df = pd.concat([df,j],ignore_index=True)

        df.columns = df.iloc[0].str.upper()  # usa primeira linha como titulos de coluna
        df = df.iloc[1:]   #remove primeira linha (cabecalho)
        #dfs = dfs.iloc[:,:1]   #matntem somente as 2 primeiras colunas
        #dfs.columns = ['ANO','VAL_STR']

        df["MARCA"] = row['MARCA']    #acrescenta coluna com a marca
        df["MODELO"] = row['MODELO']    #acrescenta coluna com a marca
        df["URL"] = row['URL']    #acrescenta coluna com a marca
        df['VALOR_N'] = df['VALOR'].replace(r',00$|R\$ |\.', '', regex=True).astype(int)
        df_anos = pd.concat([df_anos, df], ignore_index=True)
    except:
        erros.append(row['URL'])
    #if index>3:
    #    break

df_anos.to_csv(fileout_csv,index=False)
print(erros)