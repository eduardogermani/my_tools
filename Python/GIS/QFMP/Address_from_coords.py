from geopy.geocoders import Nominatim
from tqdm import tqdm
from glob import glob


def find_address(coord):
    ''' Coord format: "25.253924, 51.546298" '''
    locator = Nominatim(user_agent="myGeocoder")
    location = locator.reverse(coord, language='en')
    return location.address


#main_folder = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\SurveyAnalysis\PickupsDeliveriesRIS"
main_folder = r"D:\TTC\tmp\lixo4"
arquivos = arquivos = glob(main_folder+'/**/*.csv',recursive=True)
arquivos.sort()

tqdm_files=tqdm(arquivos)

for arq in tqdm_files:
    arq_short = arq.replace(main_folder,'')
    tqdm_files.set_description(f'file {arq_short}')
    with open(arq,'r') as filein:
        arqsai = arq[:-4]+"_address.txt"
        with open(arqsai,'w',encoding='utf8') as fileout:
            primeira=True
            tqdm_lines=tqdm(filein)
            for line in tqdm_lines:
                linesn = line.removesuffix('\n')
                if primeira:
                    fileout.write(linesn+';Address\n')
                    primeira=False
                else:
                    linha = line.split(';')
                    coordin = linha[1]+','+linha[2]
                    adress = find_address(coordin)
                    fileout.write(linesn+';'+adress+'\n')

