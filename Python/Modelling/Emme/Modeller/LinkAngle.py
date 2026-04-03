# LinkAngle.py
# by Eduardo Germani
# Script to identify the link types of an intersection and set a link atribute with the two types involved.
# This is achieved by computing the angle of the incoming links of intersection and try to identify which is the crossing way and obtain its type.
#
# Requires additional module pysqlite2 to work
#
from pysqlite2 import dbapi2 as sqlite
import getopt, tempfile, os, sys, math

def angle(xi,yi, xj, yj, xk, yk):
    if ((xk-xj)*(xj-xi)+(yk-yj)*(yj-yi))==0:
        mangle=90  #could be -90 as well, shoud fix this, but for this purpose doesn't matter
    else:
        mangle=180.*math.atan(((xk-xj)*(yj-yi)-(yk-yj)*(xj-xi))/((xk-xj)*(xj-xi)+(yk-yj)*(yj-yi)))/3.1415926+360*((((xk-xj)*(yj-yi)-(yk-yj)*(xj-xi))>0)-.5)*(((xk-xj)*(xj-xi)+(yk-yj)*(yj-yi))<0)
    return mangle

def findinlist(mlist, value, start=0):
    i = -1
    try:
        i = mlist.index(value, start)
    except ValueError:
        pass
    return i

#get a temp file name
#tmp_fd, tmp_name = tempfile.mkstemp(suffix='.db')

#create a db file and connect to it
#con = sqlite.connect(tmp_name) 
con = sqlite.connect(":memory:") 
cur = con.cursor()

cur.execute("create table nodes (adm varchar(1),centroid boolean,node integer,xi float,yi float,ui1 float,ui2 float,ui3 float,label varchar(4));")

cur.execute("create table links (adm varchar(1),twoway varchar(1),inode integer,jnode integer,length float,modes varchar(23),ltype integer,lanes float,vdf integer,ul1 float,ul2 float,ul3 float);")


fi1 = open(raw_input("Input Nodes file name "), 'r+')
fi2 = open(raw_input("Input Links file name "), 'r+')
fo = open(raw_input("Output file name "), 'w')

for line in fi1:
    cur.execute("insert into nodes (adm,node,xi,yi,ui1,ui2,ui3,label) values (?,?,?,?,?,?,?,?)", line.split())
for line in fi2:
    cur.execute("insert into links (adm,inode,jnode,length,modes,ltype,lanes,vdf,ul1,ul2,ul3) values (?,?,?,?,?,?,?,?,?,?,?)", line.split())

cur.execute("SELECT node, xi, yi FROM nodes where ui2=1")

allintersections=cur.fetchall() 
#print allintersections
counter=1
totreg=len(allintersections)

for inters in allintersections:
    intersatu=inters[0]
    cur.execute("SELECT links.inode, links.ltype, nodes.xi, nodes.yi FROM nodes,links WHERE links.jnode=:intersatu and nodes.node=links.inode and links.ltype<>9", locals())
    linkgroup=cur.fetchall()
#    print linkgroup
    for lg1 in linkgroup:
        lgatu=lg1
        linkgroupCopy=linkgroup[:]
        linkgroupCopy.remove(lgatu)
#        print linkgroupCopy
        listoftypes=list()
        for lg2 in linkgroupCopy:
#            print lg1[2],lg1[3],inters[1],inters[2],lg2[2],lg2[3]
            angleatu=angle(lg1[2],lg1[3],inters[1],inters[2],lg2[2],lg2[3])
 #           print angleatu
            if (angleatu>30 or angleatu<-30) and findinlist(listoftypes, lg1[1]*1000+lg2[1])==-1:
                listoftypes.append(lg1[1]*1000+lg2[1])
        if len(listoftypes)<>1:
            listoftypes=[-1]
        #wline=str(lg1[0])+" "+str(inters[0])+" "+str(lg2[0])+" "+str(angleatu)+" "+str(lg1[1]*1000+lg2[1])+"\n"
        wline=str(lg1[0])+" "+str(inters[0])+" "+str(listoftypes[0])+"\n"
        fo.write(wline)
    print "intersection: "+str(intersatu)+" ("+str(counter)+"/"+str(totreg)+"), with "+str(len(linkgroup))+" incoming links"
    counter+=1

fi1.close()
fi2.close()
fo.close()
cur.close()
con.close()

