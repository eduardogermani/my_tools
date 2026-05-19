#!/usr/bin/python2.5
# -*- coding: cp1252 -*-
fi = open(input("Input file name "), 'r+')
fo = open(input("Output file name "), 'w')

contador=0
for line in fi:
    if len(line)>5:
        line1 = line.replace('"','')    #tira aspas
        line2 = line1.split(";")        #separa argumentos
        line3 = line2[1].split()        #['1/1/1998', '00:00:00']
        line4 = line3[0].split("/")     #['1', '1', '1998']
        line4.reverse()
        line5 = "-".join(line4)        #1998-1-1
        line3[0] = line5
        line2[1] = " ".join(line3)
        line6 = ";".join(line2)
        fo.write(line6)
    contador +=1
    if (contador % 100000)==0:
        print(contador)
fi.close()
fo.close()