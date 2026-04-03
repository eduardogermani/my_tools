'''Roda: C:\Python\WPy64-3860\python-3.8.6.amd64\geraKML_TPI.py'''

import pandas as pd
from glob import glob

filein = r"D:\TTC\ProjetosAtivos\QFMP\TripDiary\TTS_Routes_trips_v1c_c.xlsx"
fileout = "D:/TTC/ProjetosAtivos/QFMP/TripDiary/"

      
footer = "</Folder>\n</Document>\n</kml>"



#for arq in arquivos:
primeira=True
arqxls = pd.ExcelFile(filein)
abas = arqxls.sheet_names  # see all sheet names
for aba in abas:
	if aba=="TTS_Routes_trips_v1c_a noInter":
	#if aba=="dd":
		db=arqxls.parse(aba)  # read a specific sheet to DataFrame
		db["Record-Trip"] = db["RecordID"].astype(str)+"-"+db["TripID"].astype(str)
		cnt=1
		for company in db.Company.unique():
			db_company = db.loc[db.Company == company]
			namecompany=company.strip()
			nomearqsai = fileout+namecompany+".kml"
			arqsai = open(nomearqsai,"w")
			header = f"""<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2" xmlns:gx="http://www.google.com/kml/ext/2.2" xmlns:kml="http://www.opengis.net/kml/2.2" xmlns:atom="http://www.w3.org/2005/Atom">
<Document>
<name>{namecompany}</name>
<Style id="dd1">
    <IconStyle>
        <color>ff00aa00</color>
        <scale>0.5</scale>
        <Icon>
            <href>http://maps.google.com/mapfiles/kml/shapes/shaded_dot.png</href>
        </Icon>
    </IconStyle>
</Style>
<Style id="dd2">
    <IconStyle>
        <color>ff00aaff</color>
        <scale>0.5</scale>
        <Icon>
            <href>http://maps.google.com/mapfiles/kml/shapes/shaded_dot.png</href>
        </Icon>
    </IconStyle>
</Style>
<Style id="dd3">
    <IconStyle>
        <color>ff0000aa</color>
        <scale>0.5</scale>
        <Icon>
            <href>http://maps.google.com/mapfiles/kml/shapes/shaded_dot.png</href>
        </Icon>
    </IconStyle>
</Style>
<Style id="dd4">
    <IconStyle>
        <color>ff005500</color>
        <scale>0.5</scale>
        <Icon>
            <href>http://maps.google.com/mapfiles/kml/shapes/shaded_dot.png</href>
        </Icon>
    </IconStyle>
</Style>
<Style id="dd5">
    <IconStyle>
        <color>ffaaaaff</color>
        <scale>0.5</scale>
        <Icon>
            <href>http://maps.google.com/mapfiles/kml/shapes/shaded_dot.png</href>
        </Icon>
    </IconStyle>
</Style>
<Style id="dd6">
    <IconStyle>
        <color>ffff557f</color>
        <scale>0.5</scale>
        <Icon>
            <href>http://maps.google.com/mapfiles/kml/shapes/shaded_dot.png</href>
        </Icon>
    </IconStyle>
</Style>
<Style id="dd7">
    <IconStyle>
        <color>ffadad00</color>
        <scale>0.5</scale>
        <Icon>
            <href>http://maps.google.com/mapfiles/kml/shapes/shaded_dot.png</href>
        </Icon>
    </IconStyle>
</Style>
<Style id="dd8">
    <IconStyle>
        <color>ff5555ff</color>
        <scale>0.5</scale>
        <Icon>
            <href>http://maps.google.com/mapfiles/kml/shapes/shaded_dot.png</href>
        </Icon>
    </IconStyle>
</Style>
<StyleMap id="msn_ylw-pushpin">
    <Pair>
        <key>normal</key>
        <styleUrl>#sn_ylw-pushpin</styleUrl>
    </Pair>
    <Pair>
        <key>highlight</key>
        <styleUrl>#sh_ylw-pushpin</styleUrl>
    </Pair>
</StyleMap>
"""
			arqsai.write(header)
			for vehicle in db_company.Vehicle_ID.unique():
				arqsai.write("<Folder>\n<name>"+str(vehicle)+"</name>\n")
				db_vehicle = db_company.loc[db_company.Vehicle_ID == vehicle]
				for index, veh in db_vehicle.iterrows():
					lat,long = veh["ori_coords"].split(",")
					arqsai.write("<Placemark>\n<styleUrl>#dd"+str(cnt)+"</styleUrl>\n<name>"+veh['Record-Trip']+"</name>\n<Point>\n<coordinates>"+str(long)+","+str(lat)+",0</coordinates>\n</Point>\n</Placemark>")
				arqsai.write("</Folder>\n")
			#arqsai.write("</Folder>\n")
			cnt+=1
			arqsai.write("</Document>\n</kml>")
arqsai.close()
