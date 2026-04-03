#!/usr/bin/python
# -*- coding: cp1252 -*-
import sqlite3
import pandas as pd

path = "C:/Users/eduardo.germani/Desktop/DuplaContagem/"

conn = sqlite3.connect(path+"DuplaCTG.s3db")
cursorOD = conn.cursor()
cursorES = conn.cursor()

target = open(path+"ResultsCAM.csv", 'w')


#tabela_OD = pd.read_sql_query("SELECT * from OD", con)
#tabela_ES = pd.read_sql_query("SELECT * from ES_MMP", con)

#for rowOD in cursorOD.execute("SELECT COD from OD"):
#    print(rowOD[0])

#for rowES in cursorOD.execute("SELECT COD from ES_MMP limit 10"):
#    print(rowES[0])

#for rowES in cursorES.execute("SELECT * from ES_MMP where COD=?",rowOD[0]):

cnt=0
for rowOD in cursorOD.execute("SELECT COD from ODCAM order by COD"):
    print(str(cnt)+" OD:"+rowOD[0])
    for rowES in cursorES.execute("SELECT * from ES_MMP where COD = ?",[rowOD[0]]):
        target.write(rowES[3]+","+rowES[2]+"\n")
    cnt=cnt+1

target.close()
