#!/usr/bin/python
# -*- coding: cp1252 -*-

# This script wil get the real-time travel time between your home and your work (in both directions at the current time).
# 
# You could use this script to map the real time travel times of the past day (cron job, every minute)
# To plot grpahs you could use: http://plot.ly
#
#
# If you want to plat the estimated driving times for each minute of a given day in the future, check out my gist:
# Get estimated travel times using Python and Google's distance matrix

import simplejson
import urllib.request
import time
from datetime import datetime
import os
from dotenv import load_dotenv
# Carregando as variáveis de ambiente do arquivo .env
load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")


dataini = 1535068800 #referente a 24/08/2018 0:0:0 - visitar o site https://www.unixtimestamp.com/index.php
dataini = dataini - (3*3600) # Tira 3 horas do fuso UTC (Fuso Brasilia e' -3). Verificar horario de verao

'''
https://maps.googleapis.com/maps/api/distancematrix/json?origins=-22.9891775,-47.1071283&destinations=-22.9336155,-47.0758379&departure_time=1535068800&key=XXX
https://maps.googleapis.com/maps/api/distancematrix/json?origins=-22.9891775,-47.1071283&destinations=-22.9336155,-47.0758379&departure_time=1535068800&traffic_model=pessimistic&key=XXX
https://maps.googleapis.com/maps/api/distancematrix/json?origins=-22.9891775,-47.1071283&destinations=-22.9336155,-47.0758379&departure_time=1535068800&traffic_model=optimistic&key=XXX'''

modelos = ['best_guess', 'pessimistic', 'optimistic']

for cnt in range(24):
    datatgt = dataini + (3600*cnt)
    for modelo in modelos:
        urltgt = 'https://maps.googleapis.com/maps/api/distancematrix/json?origins=-22.9891775,-47.1071283&destinations=-22.9336155,-47.0758379&departure_time='+str(datatgt)+'&traffic_model='+modelo+'&key='+google_api_key
        try:
            # Preform the request and read in the JSON data
            result_home2work = simplejson.load(urllib.request.urlopen(urltgt))
            # Get the driving time in seconds
            driving_distance =      result_home2work['rows'][0]['elements'][0]['distance']['value']
            driving_time_seconds =  result_home2work['rows'][0]['elements'][0]['duration']['value']
            driving_dit_seconds =  0
            if 'duration_in_traffic' in result_home2work['rows'][0]['elements'][0]:
                driving_dit_seconds =  result_home2work['rows'][0]['elements'][0]['duration_in_traffic']['value']
            # Append results to the file
            target = open("Results.csv", 'a')
            target.write( datetime.now().strftime('%Y-%m-%d %H:%M') + ";Distancia(m);"+str(driving_distance)+";Tempo(s) "+modelo+": "+str(driving_time_seconds)+";Tempo transito(s);"+str(driving_dit_seconds)+"\n")
            target.close()
        except Exception as e:
            print("erro na conexao, tentando novamente", cnt, modelo, e)
            time.sleep(5)

    print(cnt)
    time.sleep(5)

