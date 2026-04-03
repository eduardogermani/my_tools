#!/usr/bin/python
# -*- coding: cp1252 -*-
import sqlite3

path = "C:/Users/eduardo.germani/Desktop/DuplaContagem/"

conn = sqlite3.connect(path+"DuplaCTG.s3db")
cursorOD = conn.cursor()
cursorAT = conn.cursor()

target = open(path+"ResultsAT.csv", 'w')

cnt=0
for rowOD in cursorOD.execute("SELECT COD from ODCAM"):
    print(str(cnt)+" OD:"+rowOD[0])
    for rowAT in cursorAT.execute("SELECT * from ATRAVESSAMENTOS where COD = ?",[rowOD[0]]):
        target.write(str(rowAT[3])+","+str(rowAT[2])+"\n")
    cnt=cnt+1

target.close()
