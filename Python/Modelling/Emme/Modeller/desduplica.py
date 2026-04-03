#!/usr/bin/python2.5
# -*- coding: cp1252 -*-
fi = open(input("Input file name "), 'r+')
fo = open(input("Output file name "), 'w')

for line in fi:
    linestr = line.strip()
    vline = linestr.split()
    writeline=" "
    if line[0]==" ":
        noant=""
        for j in vline:
            if j<>noant:
                writeline+=j+" "
                if len(writeline)>70:
                    fo.write(writeline+"\n")
                    writeline=" "
                noant=j
        if len(writeline)>2:
            writeline+="\n"
    else:
        writeline=line
    fo.write(writeline)
   
fi.close()
fo.close()