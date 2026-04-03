from geopy.geocoders import Nominatim, Bing, GoogleV3
from geopy.point import Point
from unidecode import unidecode
import os
from dotenv import load_dotenv
# Carregando as variáveis de ambiente do arquivo .env
load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")
google_user_agent = os.getenv("GOOGLE_USER_AGENT")

def tiraacento(texto):
    return unidecode(texto)

def find_address(address):
    pontoDeReferencia = Point(-23.197,-46.888)
    janelaDeBusca = [Point(-24.328,-48.024),Point(-21.873,-45.883)]
    locator = GoogleV3(api_key = google_api_key, user_agent=google_user_agent)
    location = locator.geocode(address, timeout=20, bounds=janelaDeBusca)
    if not location:
        print("Google nao achou")

    return location

arqent_path = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Tabelas\PesquisasOD\enderecosODpeq9.txt"
arqsai_path = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Tabelas\PesquisasOD\enderecosOD_saida9.txt"


with open(arqent_path, "r", encoding="utf8") as arqent:
    for linha in arqent:
        vlinhatmp = linha.split(",")
        linhatmp = vlinhatmp[0]+", CIDADE DE"+vlinhatmp[1]+","+vlinhatmp[2]+","+vlinhatmp[3]
        print(linhatmp)
        local = find_address(linhatmp)
        if local:
            for i in local.raw["address_components"]:
                if "administrative_area_level_2" in i["types"]:
                    municipio = tiraacento(i["short_name"]).upper().strip()

            with open(arqsai_path, "a") as arqsai:
                municipiotgt = linha.split(",")[1].upper().strip()
                if municipio == municipiotgt:
                    arqsai.write(linha.replace("\n","")+"@"+local.address+"@"+str(local.latitude)+"@"+str(local.longitude)+"\n")
                else:
                    arqsai.write(linha.replace("\n","")+"@@ERRO! "+municipio +" != "+municipiotgt+"\n")
        else:
            with open(arqsai_path, "a") as arqsai:
                arqsai.write(linha.replace("\n","")+"@@NAO_ENCONTRADO\n")
        
