'''Roda: C:\Python\WPy64-3860\python-3.8.6.amd64\geraKML_TPI.py'''

import pandas as pd
from glob import glob

main_folder = './'

arquivos = arquivos = glob(main_folder+'/**/*.xlsx',recursive=True)

arqsai_main = main_folder+'/TPI_Routes.kml'

header = '''<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2" xmlns:gx="http://www.google.com/kml/ext/2.2" xmlns:kml="http://www.opengis.net/kml/2.2" xmlns:atom="http://www.w3.org/2005/Atom">
<Document>
	<name>TPI.kml</name>
	<Style id="sh_ylw-pushpin">
		<IconStyle>
			<scale>1.3</scale>
			<Icon>
				<href>http://maps.google.com/mapfiles/kml/pushpin/ylw-pushpin.png</href>
			</Icon>
			<hotSpot x="20" y="2" xunits="pixels" yunits="pixels"/>
		</IconStyle>
		<BalloonStyle>
		</BalloonStyle>
		<LineStyle>
			<color>ff0000ff</color>
			<width>3</width>
		</LineStyle>
	</Style>
	<Style id="sn_ylw-pushpin">
		<IconStyle>
			<scale>1.1</scale>
			<Icon>
				<href>http://maps.google.com/mapfiles/kml/pushpin/ylw-pushpin.png</href>
			</Icon>
			<hotSpot x="20" y="2" xunits="pixels" yunits="pixels"/>
		</IconStyle>
		<BalloonStyle>
		</BalloonStyle>
		<LineStyle>
			<color>ff0000ff</color>
			<width>3</width>
		</LineStyle>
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
	<Folder>
		<name>TPI</name>
		<open>1</open>
'''
        
footer = "</Folder>\n</Document>\n</kml>"

arqsai = open(arqsai_main,"w")
arqsai.write(header)

for arq in arquivos:
    primeira=True
    arqxls = pd.ExcelFile(arq)
    abas = arqxls.sheet_names  # see all sheet names
    print(arq)
    posto = arq.rstrip(".xlsx")
    arqsai.write("<Folder>\n<name>"+posto+"</name>\n")
    for aba in abas:
        if aba=="routes":
            print(aba)
            db=arqxls.parse(aba)  # read a specific sheet to DataFrame
            db.insert(0,"SurveyPoint",posto)
            print("inseriu posto")
            prid_ant = ""
            for index, row in db.iterrows():
                if row["ParentRecordId"] != prid_ant:
                    if not primeira:
                    	arqsai.write("</coordinates>\n</LineString>\n</Placemark>\n")
                    else:
                        primeira = False
                    prid_ant = row["ParentRecordId"]
                    arqsai.write("<Placemark>\n<name>"+str(prid_ant)+"</name>\n<styleUrl>#msn_ylw-pushpin</styleUrl>\n<LineString>\n<tessellate>1</tessellate>\n<coordinates>")

                arqsai.write(" "+str(row["Longitude"])+","+str(row["Latitude"])+",0\n")
    arqsai.write("</coordinates>\n</LineString>\n</Placemark>\n</Folder>\n")
arqsai.write(footer)
arqsai.close()
