# Csv2db.py
# by Eduardo Germani
# Script populate a sqlite db with data from a csv file.
# The db structure have to be coded below (lines 19 and 28)
#
# Requires additional module pysqlite2 to work
#
from pysqlite2 import dbapi2 as sqlite
import getopt, tempfile, os, sys, csv

#get a temp file name
#tmp_fd, tmp_name = tempfile.mkstemp(suffix='.db')

#create a db file and connect to it
con = sqlite.connect(raw_input("Input new db file name ")) 
#con = sqlite.connect(":memory:") 
cur = con.cursor()

cur.execute("create table data (Date integer,Route text,Direction text,Trips integer,Vehicle text,Starttime integer,StartTerminal text,Endtime integer,Endterminal text,Stops text,In_h integer,In_m integer,In_s integer,Out_h integer,Out_m integer,Out_s integer,Boardings integer,Alightings integer,Queue integer,aaa text,aab text,aac text,aad text,Load integer,Arrivetime text,Leavetime text,Timegrplbl text,ID integer,aae text,Node_ID integer,NewNode integer,Delay integer,MILEPOST real,Distance real);")

#fi = open(raw_input("Input csv file name "), 'r+')

reader=csv.reader(open(raw_input("Input csv file name "), 'r+'),delimiter=';')

reader.next()   #skip header

for line in reader:
    cur.execute("insert into data (Date, Route,Direction,Trips,Vehicle,Starttime,StartTerminal,Endtime,Endterminal,Stops,In_h,In_m,In_s,Out_h,Out_m,Out_s,Boardings,Alightings,Queue,aaa,aab,aac,aad,Load,Arrivetime,Leavetime,Timegrplbl,ID,aae,Node_ID,NewNode,Delay,MILEPOST,Distance) values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", line)

con.commit()
cur.execute("SELECT count(Date) FROM data")

allintersections=cur.fetchall() 
print allintersections

#for inters in allintersections:

cur.close()
con.close()

