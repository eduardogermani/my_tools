# O objetvo é transformar CEP ou Endereco em Coordenadas, sem usar a API do google ou Bing, que sao pagas, e da OSM que e' ruim.
import requests
import re
import time
import geopandas as gpd
import pandas as pd

def str_is_float(text):
  """Verifica se a string pode ser convertida em número"""
  try:
    return float(text)
  except ValueError:
    return -1

#O que executar:
parte1 = True   #Executa a consulta do endereço no google maps e enche arquivo com as coordenadas
parte2 = True   #Geocodifica as coordenadas e busca o número da zona de cada registro

arqent_path =   r"D:\DATA\TTC Engenharia\ET - Equipe - General\GEPR_03_ET_L45PR\TEC\Tabelas\OD\Endereços5.txt"
arqsai_parte1 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\GEPR_03_ET_L45PR\TEC\Tabelas\OD\Endereços5_parte1.txt"
zoneamento =    r"D:\DATA\TTC Engenharia\ET - Equipe - General\GEPR_03_ET_L45PR\TEC\Shapefiles\Zoneamento.shp"
arqsai_parte2 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\GEPR_03_ET_L45PR\TEC\Tabelas\OD\Endereços5_parte2.txt"

if parte1:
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
            try_again=True
            while cnt<3:
                try:
                    r = requests.get(cepurl, headers=header)
                    data = re.search(r"window.APP_INITIALIZATION_STATE=\[\[\[[^,]+,([^,]+),([^,\]]+)",r.text)  #pega as coordenadas
                    data1 = re.search(r"(https:\/\/www\.google\.com\.br\/maps\/preview\/place\/.+?)\/data",r.text)  ##pega o endereco URL para conferencia
                    if data and data1:
                        try_again=False
                        with open(arqsai_parte1, "a") as arqsai:
                            #print("local",local)
                            #arqsai.write(linha.replace("\n","")+"@"+str(data.group(1))+"@"+str(data.group(2))+"\n")
                            if data1:
                                zoom = str_is_float(data1.group(1).split(",")[-1][:-1])
                                alerta = 'OK'
                                if zoom < 11:
                                    alerta = "WARNING: POSSIVEL ERRO DE LOCALIZACAO, ZOOM MUITO GRANDE"
                                arqsai.write(linha.replace("\n","")+"$"+data1.group(1)+"$"+str(data.group(1))+"$"+str(data.group(2))+"$"+alerta+"\n")
                            else:
                                arqsai.write(linha.replace("\n","")+"$$"+str(data.group(1))+"$"+str(data.group(2))+"$WARNING: PROBLEMAS LENDO OS DADOS DE SAIDA\n")
                    break
                except:
                    print("tentando novamente...")
                    time.sleep(10)
                    cnt+=1
            if try_again:
                with open(arqsai_parte1, "a") as arqsai:
                    arqsai.write(linha.replace("\n","")+"$NAO ENCONTRADO\n")

if parte2:
    df = pd.read_csv(arqsai_parte1, sep="$", header=None, names=["Endereco", "URL", "Lon", "Lat", "Status"], encoding='unicode_escape')
    gdf_zone = gpd.read_file(zoneamento)
    print(gdf_zone.crs)
    if gdf_zone.crs != 'EPSG:4326':
        gdf_zone = gdf_zone.to_crs({'init': 'epsg:4326'})
        gdf_zone.crs = 'epsg:4326'

    # Convert df to a geopandas dataframe
    df_gpd = gpd.GeoDataFrame(df, geometry=gpd.points_from_xy(df.Lon, df.Lat))
    df_gpd.crs = 'epsg:4326'

    #junta os arquivos
    df_joined = gpd.sjoin(df_gpd, gdf_zone, predicate='within', how='left')

    df_joined[['Endereco', 'URL', 'Lon', 'Lat', 'Status', 'ID_Emme']].to_csv(arqsai_parte2, index=False, sep="$", encoding='utf-8')