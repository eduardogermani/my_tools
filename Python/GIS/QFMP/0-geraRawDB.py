'''This script reads gps data in all csv files in a folder (and subfolders), creates a unique database and break in trips based on time stopped.
The output is a csv file that can be imported to a GIS.
Roda: C:\Python\WPy64-3860\python-3.8.6.amd64\python geraTTSroutes3.py'''

import pandas as pd
from glob import glob
import os
from datetime import datetime
from tqdm import tqdm
from shapely import wkt
from shapely.geometry import LineString, Point
from pyproj import Geod

def trip_len(line):
    line_string = wkt.loads('LINESTRING('+line+')')
    geod = Geod(ellps="WGS84")
    return geod.geometry_length(line_string)


main_folder = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\SurveyData\SWS"
header = 'Vehicle_ID,Timestamp,latitude,longitude,altitude,angle,speed,params\n'
arquivos = arquivos = glob(main_folder+'/**/*.csv',recursive=True)
arquivos.sort()
arqsai_main = r"D:\DATA\TTC Engenharia\ET - Equipe - General\QFMP_01\TEC\Surveys\TTS\Scripts\TTS_RawDB.csv"

cnt=0

with open(arqsai_main,"w") as arqsai:
    arqsai.write(header)
    tqdm_files=tqdm(arquivos)
    for arq in tqdm_files:
        arq_short = arq.replace(main_folder,'')
        tqdm_files.set_description(f'file {arq_short}')

        id = os.path.basename(arq).split()[0]
        primeira = True
        with open(arq) as arqatu:
            for line in arqatu:
                if primeira: #ignore header
                    primeira = False
                else:
                    cnt+=1
                    arqsai.write(id+','+line)
            

print("Total records read: ", cnt)
