import shlex

arqpd="C:/Users/eduardo.germani/Desktop/Metr05/Emme/Database/PDlixo100a.txt"

c1ok, c2ok, c3ok = False, False, False
with open(arqpd) as f:
    vchain={} #dicionario para guardar resultados no formato: cadeia:[casos, demanda]
    mtotal=0
    for i,line in enumerate(f):
        if i<7:  #Cabecalho
            if i==3:
                cpviagem = shlex.split(line)
                cpviagem.remove("c")
                cpviagem.remove("<aux.")
                cpviagem.remove("transit>")
                cpviagem.remove("<transit>")
                cpviagem.remove("(perceived)")
                c1ok=True
                #print(cpviagem)
            elif i==4:
                cpspat = shlex.split(line)
                cpspat.remove("c")
                cpspat.remove("<aux.")
                cpspat.remove("transit>")
                cpspat.remove("(perceived)")
                c2ok=True
                #print(cpspat)
            elif i==5:
                cpsptr = shlex.split(line)
                cpsptr.remove("c")
                cpsptr.remove("<transit>")
                cpsptr.remove("(perceived)")
                c3ok=True
                #print(cpsptr)
        elif line[0]!="c" and len(line)>1 and c1ok and c2ok and c3ok:
            schain=""
            mOD=[]
            mSubPath=[]
            a = shlex.split(line)  #tem que usar shlex por causa do espaco dentro das aspas (nome da linha)
            #print("aOrig: ",a)
            for item in range(len(cpviagem)):
                mOD.append(a.pop(0))
            while a:
                if a[1]=="-":
                    for item in range(len(cpspat)):
                        mSubPath.append(a.pop(0))
                else:
                    schain+=a[0]
                    for item in range(len(cpsptr)):
                        mSubPath.append(a.pop(0))
                #print("a: ",a)
                #print("mOD: ",mOD)
                #print("mSubPath: ",mSubPath)
            mtotal+=1
            if schain in vchain:
                vchain[schain]+=float(mOD[4])  # 1 para numero de caosos
            else:
                vchain[schain]=float(mOD[4])  # 1 para numero de caosos

print("Total: ",mtotal)
print("Cadeias: ",sorted(vchain.items(), key = lambda kv:(kv[1], kv[0]), reverse=True)) 
