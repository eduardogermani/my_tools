from geopy.geocoders import Nominatim, Bing, GoogleV3
from geopy.point import Point
import os
from dotenv import load_dotenv
# Carregando as variáveis de ambiente do arquivo .env
load_dotenv()

bing_api_key = os.getenv("BING_API_KEY")
bing_user_agent = os.getenv("BING_USER_AGENT")
google_api_key = os.getenv("GOOGLE_API_KEY")
google_user_agent = os.getenv("GOOGLE_USER_AGENT")


def find_address(address):
    pontoDeReferencia = Point(-23.197,-46.888)
    janelaDeBusca = [Point(-24.328,-48.024),Point(-21.873,-45.883)]
    locator = Nominatim(user_agent="myGeocoder")
    location = locator.geocode(address, language='pt', timeout=20)
    if not location:
        print("OSM nao achou")
        locator = Bing(api_key = bing_api_key, user_agent=bing_user_agent)
        location = locator.geocode(address, timeout=20, user_location=pontoDeReferencia)
    if not location:
        print("Bing nao achou")
        locator = GoogleV3(api_key = google_api_key, user_agent=google_user_agent)
        location = locator.geocode(address, timeout=20, bounds=janelaDeBusca)
    if not location:
        print("Google nao achou")

    return location

arqent_path = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Tabelas\PesquisasOD\enderecosODpeq2.txt"
arqsai_path = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Tabelas\PesquisasOD\enderecosOD_saida2.txt"


with open(arqent_path, "r", encoding="utf8") as arqent:
    for linha in arqent:
        print(linha)
        local = find_address(linha)
        if local:
            with open(arqsai_path, "a") as arqsai:
                arqsai.write(linha.replace("\n","")+"@"+local.address+"@"+str(local.latitude)+"@"+str(local.longitude)+"\n")
        else:
            with open(arqsai_path, "a") as arqsai:
                arqsai.write(linha.replace("\n","")+"@NAO ENCONTRADO\n")
