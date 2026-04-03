# O objetvo é transformar CEP ou Endereco em Coordenadas, sem usar a API do google ou Bing, que sao pagas, e da OSM que e' ruim.
import requests
import re
import time

arqent_path = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\LEV_DADOS\Pesquisa\OD\Novos trechos\EnderecosOD3.txt"
arqsai_path = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\LEV_DADOS\Pesquisa\OD\Novos trechos\EnderecosOD3_saida.txt"

#Informações para fingir ser um navegador
header = {
  "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/50.0.2661.75 Safari/537.36",
  "X-Requested-With": "XMLHttpRequest"
}

url = r'https://www.google.com.br/maps/place/'
url = r'https://www.google.com.br/maps/search/'

with open(arqent_path, "r", encoding="utf8") as arqent:
    for linha in arqent:
        #linha = " - SAO CARLOS - SAO PAULO"
        print("Endereço: ",linha.replace("\n","")),
        cepurl = url+linha.strip().replace('-','').replace(' ','+')
        #print('CepUrl', cepurl)
        cnt=0
        while cnt<3:
            try:
                r = requests.get(cepurl, headers=header)
                data = re.search(r"window.APP_INITIALIZATION_STATE=\[\[\[[^,]+,([^,]+),([^,\]]+)",r.text)  #pega as coordenadas
                data1 = re.search(r"(https:\/\/www\.google\.com\.br\/maps\/preview\/place\/.+)\/data",r.text)  ##pega o endereco URL para conferencia
                if data:
                    with open(arqsai_path, "a") as arqsai:
                        #print("local",local)
                        #arqsai.write(linha.replace("\n","")+"@"+str(data.group(1))+"@"+str(data.group(2))+"\n")
                        if data1:
                            arqsai.write(linha.replace("\n","")+"$"+data1.group(1)+"$"+str(data.group(1))+"$"+str(data.group(2))+"\n")
                        else:
                            arqsai.write(linha.replace("\n","")+"$$"+str(data.group(1))+"$"+str(data.group(2))+"\n")
                else:
                    with open(arqsai_path, "a") as arqsai:
                        arqsai.write(linha.replace("\n","")+"$NAO ENCONTRADO\n")
                break
            except:
                print("tentando novamente...")
                time.sleep(10)
                cnt+=1
                