strfilein = r"D:\TTC\ProjetosAtivos\QFMP\Emme\RedeOSM\Database\transit_lines_4.csv"
strfileout = r"D:\TTC\ProjetosAtivos\QFMP\Emme\RedeOSM\Database\transit_lines_4_out.csv"


with open(strfileout,"w") as fileout:
    fileout.write("TRIP_ID,SEQ,NODE\n")
    with open(strfilein,"r") as filein:
        for line in filein:
            if line[0]=="a":
                tripID = line[1:].split(",")[0].replace("'","")
                seq=1
            elif line[0]==" " and line != "  path=no\n":
                node = line[1:].split(",")[0].strip()
                fileout.write(tripID+","+str(seq)+","+node+"\n")
                seq+=1

