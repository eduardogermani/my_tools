#!/usr/bin/python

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

# To get cooordinates -> Google maps -> right-click -> What's here -> coordinates see bottom of card

trecho_ida=[[1, "-23.9854345,-46.2948989", "-23.9611919,-46.3059231" ],
                [2, "-23.9611919,-46.3059231", "-23.9350591,-46.3154354" ],
                [3, "-23.9350591,-46.3154354", "-23.9305369,-46.3326975" ],
                [4, "-23.9305369,-46.3326975", "-23.9286016,-46.3646574" ],
                [5, "-23.9286016,-46.3646574", "-23.927599,-46.3906226" ],
                [6, "-23.927599,-46.3906226", "-23.9185375,-46.4157577" ],
                [7, "-23.9185375,-46.4157577", "-23.8935808,-46.4342295" ],
                [8, "-23.8935808,-46.4342295", "-23.8674765,-46.4184959" ],
                [9, "-23.8674765,-46.4184959", "-23.8572846,-46.361431" ],
                [10,"-23.8572846,-46.361431", "-23.9132372,-46.290738" ],
                [11,"-23.9132372,-46.290738", "-23.9613914,-46.2732643" ],
                [12,"-23.9615066,-46.2732576", "-23.9645406,-46.283105" ],
                [13,"-23.9647273,-46.2829652", "-23.9620668,-46.2731066" ],
                [14,"-23.9613914,-46.2732643", "-23.9864306,-46.2654349" ],
                [15,"-23.9864306,-46.2654349", "-23.9889676,-46.260984" ],
                [16,"-23.9889676,-46.260984", "-23.992195,-46.2724284" ],
                [17,"-23.992195,-46.2724284", "-23.985412,-46.2949197" ],
                [18,"-23.9896435,-46.2988075", "-23.9922811,-46.2724318" ],
                [19,"-23.9922807,-46.2724374", "-23.9892189,-46.2604495" ],
                [20,"-23.9892189,-46.2604495", "-23.9865931,-46.2652939" ],
                [21,"-23.9865931,-46.2652939", "-23.961464,-46.2731465" ],
                [22,"-23.9621014,-46.2729006", "-23.9645459,-46.2831893" ],
                [23,"-23.9645459,-46.2831893", "-23.9621014,-46.2729006" ],
                [24,"-23.961464,-46.2731465", "-23.9146699,-46.2897015" ],
                [25,"-23.9146699,-46.2897015", "-23.8572209,-46.362003" ],
                [26,"-23.8572209,-46.362003", "-23.8664168,-46.4179397" ],
                [27,"-23.8664168,-46.4179397", "-23.8937688,-46.4342287" ],
                [28,"-23.8937688,-46.4342287", "-23.9187712,-46.4155668" ],
                [29,"-23.9187712,-46.4155668", "-23.9277557,-46.391226" ],
                [30,"-23.9277557,-46.391226", "-23.9299535,-46.3559874" ],
                [31,"-23.9299535,-46.3559874", "-23.9366829,-46.331555" ],
                [32,"-23.9366829,-46.331555", "-23.9380474,-46.3226864" ],
                [33,"-23.9380474,-46.3226864", "-23.9576939,-46.3229182" ],
                [34,"-23.9576939,-46.3229182", "-23.961071,-46.316031" ],
                [35,"-23.961071,-46.316031", "-23.9611626,-46.3062728" ],
                [36,"-23.9611626,-46.3062728", "-23.9895409,-46.2988472" ],
				[37,"-23.9612951,-46.3060966", "-23.9853039,-46.2950938" ],
				[38,"-23.9348121,-46.3158995", "-23.961288,-46.3061038" ],
				[39,"-23.9306748,-46.3330121", "-23.9352181,-46.3155944" ],
				[40,"-23.9293251,-46.3654053", "-23.9307948,-46.332849" ],
				[41,"-23.9276873,-46.3906156", "-23.9295647,-46.3648966" ],
				[42,"-23.9297986,-46.3559929", "-23.9276699,-46.3912383" ],
				[43,"-23.9346301,-46.3286202", "-23.9297737,-46.3562538" ],
				[44,"-23.9362231,-46.3208389", "-23.9346301,-46.3286202" ],
				[45,"-23.9576274,-46.3228362", "-23.9362767,-46.3208251" ],
				[46,"-23.961071,-46.316031", "-23.9576939,-46.3229182" ],
				[47,"-23.9607665,-46.3063842", "-23.9608603,-46.3161322" ],
				[48,"-23.9896212,-46.2987658", "-23.9611258,-46.3060908" ]]


# API keys (Google)
# request them here: https://developers.google.com/maps/documentation/distance-matrix/get-api-key
# I use 2 API's to bypass the limitations (if you run this script every minute, you'll need 2 keys)
API = ["XX", "YY", "ZZ"]

qtdchaves = len(API)
cnt1=0

while True:
    for cnt in range(48):
        # Create the GET requests
        url_home2work = "https://maps.googleapis.com/maps/api/distancematrix/json?origins="+trecho_ida[cnt][1] + "&destinations=" +trecho_ida[cnt][2]+"&mode=driving&traffic_model=best_guess&departure_time=now&language=en-EN&sensor=false&key=" + API[cnt1%qtdchaves]

        try:
            # Preform the request and read in the JSON data
            result_home2work = simplejson.load(urllib.request.urlopen(url_home2work))
            # Get the driving time in seconds
            driving_distance_home2work =     result_home2work['rows'][0]['elements'][0]['distance']['value']
            driving_time_seconds_home2work = result_home2work['rows'][0]['elements'][0]['duration']['value']
            driving_dit_seconds =  0
            if 'duration_in_traffic' in result_home2work['rows'][0]['elements'][0]:
                driving_dit_seconds =  result_home2work['rows'][0]['elements'][0]['duration_in_traffic']['value']

            # Append results to the file
            target = open("Results.csv", 'a')
            target.write( datetime.now().strftime('%Y-%m-%d %H:%M') + ";Trecho;" + str(trecho_ida[cnt][0])+";Distancia(m);"+str(driving_distance_home2work)+";Tempo(s);"+str(driving_time_seconds_home2work)+";Tempo no transito(s);"+str(driving_dit_seconds)+"\n")
            target.close()
        except Exception as e:
            print("erro na conexao, pulou ", cnt, e)

    cnt1+=1
    print(cnt1)

    time.sleep(3600)
