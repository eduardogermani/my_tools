import requests
import pandas as pd

#A url que você quer acesssar
#url ='https://www.tabelafipebrasil.com/carros/FIAT/modelo/UNO/2001'

urlfile = r'D:\DATA\Git\Python\TabelaFipe\Versao2023\url_tabelafipe.csv'
fileout = r'D:\DATA\Git\Python\TabelaFipe\Versao2023\url_tabelafipe.sai'

#Informações para fingir ser um navegador
header = {
  "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.75 Safari/537.36",
  "X-Requested-With": "XMLHttpRequest"
}
dresul={}
cnt = 0

with open(urlfile, 'r') as urls:
    for url in urls:
        try:
            r = requests.get(url, headers=header)
            #E finalmente usamos a função read_html do pandas
            dfs = pd.read_html(r.text)
            df = dfs[0]
            df.columns = df.iloc[0]
            df = df[1:]
            dresul[url] = df["Valor"].replace('[R\$,]', '', regex=True).astype(float).mean()
            print(cnt)
            cnt += 1
        except:
            #Se nao achou modelo-ano, procura so' o modelo
            try:
                url_marca = url[:url.find('/modelo')]
                r = requests.get(url_marca, headers=header)
                dfs = pd.read_html(r.text)
                df = dfs[0]
                df.columns = df.iloc[0]
                df = df[1:]
                dresul[url] = df["Valor"].replace('[R\$,]', '', regex=True).astype(float).mean()
                print(cnt)
                cnt += 1
            except:




            dresul[url] = "ERRO"


with open(fileout, 'w') as file_o:
    for reg in dresul:
        file_o.write(reg.replace("\n","") + ":" + str(dresul[reg])+"\n")
