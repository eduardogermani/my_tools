#!/usr/bin/python2.5
# -*- coding: utf-8 -*-

fin = open('P:/SETP_25-Onibus_Rod_SP/TECNICA/Emme/Scripts/lixo1.in','r')
fout1=open('P:/SETP_25-Onibus_Rod_SP/TECNICA/Emme/Scripts/lixo2.in','w')

for line in fin:
    line = line.rstrip("\n")
    line_cab =  line[:line.find("path=yes")+9]
    line_itin = line[line.find("path=yes")+9:]
    line_itin_splt = line_itin.split()
    line_itin_splt.reverse()
    line_itin_reverse = " ".join(line_itin_splt)
   
    fout1.write(line_cab+line_itin_reverse+"\n")

fin.close()
fout1.close()    
