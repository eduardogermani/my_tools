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

trecho_ida=[    [1, "-23.9611919,-46.3059231", "-23.9737137,-46.3094619"  ],
                [2, "-23.9350591,-46.3154354", "-23.9469387,-46.3238752"  ],
                [3, "-23.9305369,-46.3326975", "-23.93451,-46.326727"     ],
                [4, "-23.9286016,-46.3646574", "-23.9272758,-46.3567548"  ],
                [5, "-23.927599,-46.3906226", "-23.9272364,-46.3844034"   ],
                [6, "-23.9185375,-46.4157577", "-23.9239539,-46.4113133"  ],
                [7, "-23.8935808,-46.4342295", "-23.9059956,-46.4337432"  ],
                [8, "-23.8674765,-46.4184959", "-23.8805388,-46.4356365"  ],
                [9, "-23.8572846,-46.361431", "-23.8563146,-46.4072251"   ],
                [10, "-23.9132372,-46.290738", "-23.8854068,-46.3432951"  ],
                [11, "-23.9613914,-46.2732643", "-23.9387059,-46.2950871" ],
                [12, "-23.9645406,-46.283105", "-23.9631738,-46.2807076"  ],
                [13, "-23.9620668,-46.2731066", "-23.9631731,-46.2810113" ],
                [14, "-23.9864306,-46.2654349", "-23.9745389,-46.2754075" ],
                [15, "-23.9889676,-46.260984", "-23.9879777,-46.2647098"  ],
                [16, "-23.992195,-46.2724284", "-23.9921841,-46.2695853"  ],
                [17, "-23.985412,-46.2949197", "-23.990112,-46.28971"     ],
                [18, "-23.9922811,-46.2724318", "-23.989067,-46.2926385"  ],
                [19, "-23.9892189,-46.2604495", "-23.991375,-46.2693228"  ],
                [20, "-23.9865931,-46.2652939", "-23.9878568,-46.2638748" ],
                [21, "-23.961464,-46.2731465", "-23.9738946,-46.275769"   ],
                [22, "-23.9645459,-46.2831893", "-23.9506326,-46.2865603" ],
                [23, "-23.9621014,-46.2729006", "-23.9661111,-46.2802359" ],
                [24, "-23.9146699,-46.2897015", "-23.9383963,-46.2977711" ],
                [25, "-23.8572209,-46.362003", "-23.8792643,-46.3766721"  ],
                [26, "-23.8664168,-46.4179397", "-23.860873,-46.4046163"  ],
                [27, "-23.8937688,-46.4342287", "-23.8804628,-46.4372895" ],
                [28, "-23.9187712,-46.4155668", "-23.9071591,-46.4317732" ],
                [29, "-23.9277557,-46.391226", "-23.9227273,-46.4110722"  ],
                [30, "-23.9299535,-46.3559874", "-23.9264887,-46.3857523" ],
                [31, "-23.9366829,-46.331555", "-23.933635,-46.3497506"   ],
                [32, "-23.9380474,-46.3226864", "-23.9372902,-46.3304686" ],
                [33, "-23.9576939,-46.3229182", "-23.9491012,-46.327085"  ],
                [34, "-23.961071,-46.316031", "-23.9592565,-46.3256673"   ],
                [35, "-23.9611626,-46.3062728", "-23.9606635,-46.3129205" ],
                [36, "-23.9895409,-46.2988472", "-23.9772343,-46.3089757" ],
				[37, "-23.9853039,-46.2950938", "-23.9728056,-46.3076898" ],
				[38, "-23.961288,-46.3061038", "-23.9612404,-46.3061705"  ],
				[39, "-23.9352181,-46.3155944", "-23.9327076,-46.3265629" ],
				[40, "-23.9307948,-46.332849", "-23.9292731,-46.3652667"  ],
				[41, "-23.9295647,-46.3648966", "-23.9294387,-46.3837229" ],
				[42, "-23.9276699,-46.3912383", "-23.9292327,-46.3842512" ],
				[43, "-23.9297737,-46.3562538", "-23.9298639,-46.3563106" ],
				[44, "-23.9346301,-46.3286202", "-23.9353799,-46.3269165" ],
				[45, "-23.9362767,-46.3208251", "-23.9469319,-46.3305803" ],
				[46, "-23.9576939,-46.3229182", "-23.9598179,-46.3215908" ],
				[47, "-23.9608603,-46.3161322", "-23.9614933,-46.3082637" ],
				[48, "-23.9611258,-46.3060908", "-23.9611993,-46.3060352" ]]

# API keys (Google)
# request them here: https://developers.google.com/maps/documentation/distance-matrix/get-api-key
# I use 2 API's to bypass the limitations (if you run this script every minute, you'll need 2 keys)
API1 = "XX" # Non existing example key
API2 = "XX" # Non existing example key

cnt1=0

while True:

    for cnt in range(48):

        # Create the GET requests
        url_home2work = "https://maps.googleapis.com/maps/api/distancematrix/json?origins="+trecho_ida[cnt][1] + "&destinations=" +trecho_ida[cnt][2]+"&mode=driving&traffic_model=best_guess&departure_time=now&language=en-EN&sensor=false&key=" + API1

        try:
            # Preform the request and read in the JSON data
            result_home2work = simplejson.load(urllib.request.urlopen(url_home2work))
            # Get the driving time in seconds
            driving_distance_home2work = result_home2work['rows'][0]['elements'][0]['distance']['value']
            driving_time_seconds_home2work = result_home2work['rows'][0]['elements'][0]['duration_in_traffic']['value']

            # Append results to the file
            target = open("Results.csv", 'a')
            target.write( datetime.now().strftime('%Y-%m-%d %H:%M') + ";Trecho;" + str(trecho_ida[cnt][0])+";Distancia(m);"+str(driving_distance_home2work)+";Tempo(s);"+str(driving_time_seconds_home2work)+"\n")
            target.close()
        except Exception:
            print("erro na conexao")

    cnt1+=1
    print(cnt1)

    time.sleep(3600)
