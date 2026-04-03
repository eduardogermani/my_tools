# Script para tirar dados estatísticos a partir de arquivo PATH DETAILS de análise da alocacao do transporte coletivo
# O PATH DETAILS deve ser tirado SEM NENHUMA ANÁLISE NO "Items dor OD pairs"

import shlex
from datetime import datetime
start = datetime.now()

arqpd = "C:/Users/eduardo.germani/Documents/New_Project/Database/PDteste1.txt"
arqsai = "C:/Users/eduardo.germani/Desktop/Metr05/Emme/Database/PDResul.txt"

c1ok, c2ok, c3ok = False, False, False
with open(arqpd) as f:
    vchain = {}  # dicionario para guardar resultados no formato: cadeia:[casos, demanda]
    mtotal = 0
    for line in f:
        # cabecalho
        if line[:19] == "c orig dest pathnum":  # enche vetor cpviagem com os cabecalhos das variáveis de viagem
            cpviagem = shlex.split(line)
            cpviagem.remove("c")
            cpviagem.remove("<aux.")
            cpviagem.remove("transit>")
            cpviagem.remove("<transit>")
            try:
                cpviagem.remove("(perceived)")
            except ValueError:
                pass
            c1ok = True
            # print(cpviagem)
        elif line[:21] == "c      <aux. transit>":  # enche vetor cpspat com os cabecalhos das variáveis do modo a pé
            cpspat = shlex.split(line[21:])
            try:
                cpspat.remove("(perceived)")
            except ValueError:
                pass
            c2ok = True
            # print(cpspat)
        elif line[:16] == "c      <transit>":  # enche vetor cpsptr com os cabecalhos das variáveis dos modos de transporte colevivo
            cpsptr = shlex.split(line[16:])
            try:
                cpsptr.remove("(perceived)")
            except ValueError:
                pass
            c3ok = True
            # print(cpsptr)
        # linha de dados
        elif line[0] != "c" and len(line) > 1 and c1ok and c2ok and c3ok:
            schain = ""
            mOD = []
            mSubPath = []
            a = shlex.split(line)  # tem que usar shlex por causa do espaco dentro das aspas (nome da linha)
            # print("aOrig: ",a)
            for item in range(len(cpviagem)):
                mOD.append(a.pop(0))
            while a:
                if a[1] == "-":
                    for item in range(len(cpspat)):
                        mSubPath.append(a.pop(0))
                else:
                    schain += a[0]
                    for item in range(len(cpsptr)):
                        mSubPath.append(a.pop(0))
            # print("a: ", a)
            # print("mOD: ", mOD)
            # print("mSubPath: ", mSubPath)
            mtotal += 1
            if schain in vchain:
                vchain[schain] += float(mOD[cpviagem.index("vol")])  # 1 para numero de caosos
            else:
                vchain[schain] = float(mOD[cpviagem.index("vol")])  # 1 para numero de caosos
with open(arqsai, 'w') as f:
    for item in vchain:
        while item.lower().count('mm')>0:    # troca mm por m (nao tem mm na OD)
            item=item.lower().replace('mm','m')
        while item.lower().count('rr')>0:    # troca rr por r (nao tem rr na OD)
            item=item.lower().replace('rr','r')
        item=item.replace
 
        f.write("{cadeia};{valor}\n".format(cadeia = item, valor = vchain[item]))

# print("Total: ", mtotal)
# print("Cadeias: ", sorted(vchain.items(), key = lambda kv: (kv[1], kv[0]), reverse = True))

print("programa finalizado. Runtime = ", datetime.now() - start)
