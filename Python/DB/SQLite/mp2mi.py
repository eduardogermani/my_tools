# Mp2Mi.py
# by Eduardo Germani
# Script to convert GIS (polish format) to Mapinfo interchange (Mif and Mid) format
#
#
fi = open(input("Input file name "), 'r+')
mfilename = input("Output file name (mif, mid) ")
mfilemid = mfilename+".mid"
mfilemif = mfilename+".mif"
fomid = open(mfilemid, 'w')
fomif = open(mfilemif, 'w')

text="Version 300               \n\
Charset \"WindowsLatin1\"     \n\
Delimiter \",\"                   \n\
CoordSys Earth Projection 1, 104\n\
Columns 8                      \n\
  TYPE Char(12)                 \n\
  LABEL Char(120)               \n\
  CITYIDX Char(12)              \n\
  ROADID Char(12)               \n\
  ROUTEPARAM Char(40)           \n\
  DIRINDICATOR Char(1)          \n\
  SPEEDRANGE Char(1)            \n\
  ROUTECLASS Char(1)            \n\
Data                            \n\
\n"
fomif.write(text)

lvalendo=False
for line in fi:
    if line[0:10] == "[POLYLINE]":
          lvalendo=True
          vTYPE=""
          vLABEL=""
          vCityIdx=""
          vRoadID=""
          vRouteParam=""
          vDirIndicator="0"
          vSpeedrange="0"
          vRouteclass="0"
          vData0=""
    if lvalendo:
        if line[0:5] == "Type=":
            vTYPE=line[5:]
        elif line[0:6] == "Label=":
            vLABEL=line[6:]
        elif line[0:13] == "DirIndicator=":
            vDirIndicator=line[13:]
        elif line[0:8] == "CityIdx=":
            vCityIdx=line[8:]
        elif line[0:7] == "RoadID=":
            vRoadID=line[7:]
        elif line[0:11] == "RouteParam=":
            vRouteParam=line[11:]
            vtmp=vRouteParam.split(",")
            vSpeedrange=vtmp[0]
            vRouteclass=vtmp[1]
        elif line[0:6] == "Data0=":
            vData0=line[6:]
        elif line[0:5] == "[END]":
            lvalendo=False
            if len(vData0)>0:
                vpline=vData0.strip().split(",")
                #print(vpline)
                #MIF
                fomif.write("Pline "+str(int(len(vpline)/2))+"\n")
                cj=1
                for xy in vpline:
                    if cj%2 == 1:   #se for impar
                        #fomif.write(xy[1:]+" ")
                        tmpy=xy[1:]
                    else:
                        fomif.write(xy[:-1]+" "+tmpy+"\n")
                    cj+=1
                fomif.write("    Pen (1,2,16711935)\n")
                #MID
                fomid.write('"'+vTYPE.strip()+'","'+vLABEL.strip()+'","'+vCityIdx.strip()+'","'+vRoadID.strip()+'","'+vRouteParam.strip()+'","'+vDirIndicator.strip()+'","'+vSpeedrange.strip()+'","'+vRouteclass.strip()+'"\n')
fomid.close()
fomif.close()
fi.close()
