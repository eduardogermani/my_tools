'''Consulta o site www.tabelafipebrasil.com e pega todos as marcas e modelos de automóveis, salva em arquivo texto.
    Nota: precisa instalar o bs4 e o lxml que nao estao na biblioteca padrao do python (pip install bs4 e pip install lxml)'''

import requests
import pandas as pd
import unicodedata
import bs4 as bs
from tqdm import tqdm

def tira_acentos(string: str) -> str:
    normalized = unicodedata.normalize('NFD', string)
    return ''.join([l for l in normalized if not unicodedata.combining(l)])

#def hiperlinkDaTabela(string: str) -> str

#A url que você quer acesssar
#url ='https://www.tabelafipebrasil.com/carros/FIAT/modelo/UNO/2001'

url = r'https://www.tabelafipebrasil.com/carros/'
fileout_csv= r'D:\DATA\OneDrive\Git\Python\WebScraping\TabelaFipe\Versao2023\estrutura_site_EPR_2025.csv'
#fileout_parquet= r'D:\DATA\OneDrive\Git\Python\TabelaFipe\Versao2023\estrutura_site.parquet'

#Informações para fingir ser um navegador
header = {
  "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.75 Safari/537.36",
  "X-Requested-With": "XMLHttpRequest"
}
dresul={}
cnt = 0

marcas=("Acura","Agrale","Alfa-Romeo","AM-Gen","Asia-Motors","Aston-Martin","Audi","Baby","BMW","BRM","Bugre","CAB-Motors","Cadillac","Caoa-Chery","CBT-Jipe","Chana","Changan","Chery","GM---CHEVROLET","Chrysler","Citroën","Cross-Lander","D2D","Daewoo","Daihatsu","Dodge","Effa","Engesa","Envemo","Ferrari","Fiat","Fibravan","Ford","Foton","Fyber","Geely","Great-Wall","Gurgel","GWM","Hafei","Hitech-Electric","Honda","Hyundai","Isuzu","Iveco","Jac","Jaguar","Jeep","Jinbei","JPX","Kia-Motors","Lada","Lamborghini","Land-Rover","Lexus","Lifan","Lobini","Lotus","Mahindra","Maserati","Matra","Mazda","Mclaren","Mercedes-Benz","Mercury","MG","MINI","Mitsubishi","Miura","Nissan","Peugeot","Plymouth","Pontiac","Porsche","RAM","Rely","Renault","Rolls-Royce","Rover","Saab","Saturn","Seat","Shineray","smart","Ssangyong","Subaru","Suzuki","TAC","Toyota","Troller","VW---VOLKSWAGEN","Volvo","Wake","Walk")

df_modelos = pd.DataFrame()
erros=[]
cab=['MODELO', 'URL']

tqdm_marcas=tqdm(marcas)

for marca in tqdm_marcas:
    tqdm_marcas.set_description(f'marca: {marca:20}')
    url_atu=url+marca
    try:
        #print(marca)
        r = requests.get(url_atu, headers=header)
        #dfs = pd.read_html(r.text)  #esta veriável é uma lista que contém um dataframes como elementos. As vezes a tabela e´cortada por um anuncio, ai vem em mais de um elemento da lista
        #df = pd.DataFrame()
        #for j in dfs:
        #    df = pd.concat([df,j],ignore_index=True)
        #df = df.iloc[1:]   #remove primeira linha (cabecalho)
        #df["marca"] = marca    #acrescenta coluna com a marca
        #df_modelos = pd.concat([df_modelos, df], ignore_index=True)

        #pega hiperlink da tabela
        soup = bs.BeautifulSoup(r.text, 'lxml')
        #parsed_table = soup.find_all('table')[0]
        parsed_table = soup.find_all('table')
        dat=[]
        for parsed_t in parsed_table:
            for row in parsed_t.find_all('tr'):
                for td in row.find_all('td'):
                    if td.find('a'):
                        if not "/FIPE/" in td.a['href']:
                            dat.append([td.a.text,td.a['href']])
        dfe = pd.DataFrame(dat, columns=cab)
        dfe["MARCA"] = marca    #acrescenta coluna com a marca
        #print(dfe.head(100))
        #input("qquer tecla...")
        df_modelos = pd.concat([df_modelos, dfe], ignore_index=True)
    except:
        erros.append(url_atu)

#df_modelos.columns = ['COD','MODELO','MARCA']
#df_modelos['MARCA'] = df_modelos['MARCA'].str.upper().str.replace(' ','-').str.replace('.','').apply(tira_acentos)
#df_modelos['MODELO'] = df_modelos['MODELO'].str.upper().str.replace(' ','-').str.replace('.','').str.replace('/','-').apply(tira_acentos)
#df_modelos['URL'] = r'https://www.tabelafipebrasil.com/carros/'+df_modelos['MARCA']+"/"+df_modelos['MODELO']

df_modelos.to_csv(fileout_csv,index=False)
#df_modelos.to_parquet(fileout_parquet,index=False)
print(erros)


