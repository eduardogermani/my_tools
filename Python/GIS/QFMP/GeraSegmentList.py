import ast

strfilein = r"D:\TTC\ProjetosAtivos\QFMP\Emme\RedeOSM\Database\transit_lines_4.csv"
strfileout = r"D:\TTC\ProjetosAtivos\QFMP\Emme\RedeOSM\Database\transit_lines_4.dct"


dicLines = {}
tripID = ""
with open(strfileout,"w") as fileout:
    fileout.write("{")
    with open(strfilein,"r") as filein:
        for line in filein:
            if line[0]=="a":
                if tripID in dicLines:
                    fileout.write(tripID + ":["+(dicLines[tripID])+"],\n")
                tripID = line[1:].split(",")[0]
                #tripID = line[1:].split(",")[0].replace("'","")
                dicLines[tripID] = ""
            elif line[0]==" " and line != "  path=no\n":
                node = line[1:].split(",")[0].strip()
                if len(dicLines[tripID]):
                    dicLines[tripID] = dicLines[tripID]+","+node
                else:
                    dicLines[tripID] = dicLines[tripID]+node
    fileout.write("}")
    #precisa tirar a ultima virgula

#load file contents as dictionary
with open(strfileout,"r") as fileDictIn:
    contents = fileDictIn.read()
    dictionary = ast.literal_eval(contents)

print(dictionary)