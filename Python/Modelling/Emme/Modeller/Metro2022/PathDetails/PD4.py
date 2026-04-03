# Script para tirar dados estatísticos a partir de arquivo PATH DETAILS de análise da alocacao do transporte coletivo
# O PATH DETAILS deve ser tirado SEM NENHUMA ANÁLISE NO "Items dor OD pairs"

import shlex
from datetime import datetime


start = datetime.now()

arqpd = "D:/TTC/ProjetosAtivos/Metr05-SomenteBackupNAOUSAR/PathDetails/PD01"
arqsai = "D:/TTC/ProjetosAtivos/Metr05-SomenteBackupNAOUSAR/PathDetails/PDresul01.txt"
arqsai2 = "D:/TTC/ProjetosAtivos/Metr05-SomenteBackupNAOUSAR/PathDetails/PDresulestac01.txt"

c1ok, c2ok, c3ok = False, False, False
with open(arqpd) as f:
    vchain = {}  # dicionario para guardar resultados no formato: cadeia:[demanda]
    vestac = {}  # dicionario para guardar resultados no formato: estacao:[demanda]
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
            # print(cpspat)   # ['mode', '-', 'node']
        elif line[:16] == "c      <transit>":  # enche vetor cpsptr com os cabecalhos das variáveis dos modos de transporte colevivo
            cpsptr = shlex.split(line[16:])
            try:
                cpsptr.remove("(perceived)")
            except ValueError:
                pass
            c3ok = True
            # print(cpsptr)   # ['mode', 'line', 'node']
        # linha de dados
        elif line[0] != "c" and len(line) > 1 and c1ok and c2ok and c3ok:
            # schain = ""
            mOD = []
            mSubPath = []
            a = shlex.split(line)  # tem que usar shlex por causa do espaco dentro das aspas (nome da linha)
            # print("aOrig: ",a)
            for item in range(len(cpviagem)):
                mOD.append(a.pop(0))
            while a:
                mSubPath.append([])
                if a[1] == "-":
                    for item in range(len(cpspat)):
                        mSubPath[-1].append(a.pop(0))
                else:
                    # schain += a[0]
                    for item in range(len(cpsptr)):
                        mSubPath[-1].append(a.pop(0))
            # print("a: ", a)
            # print("mOD: ", mOD)             # ['2', '1', '1', '1', '0', '2']
            # print("mSubPath: ", mSubPath)   # [['a', '-', '1046'], ['a', '-', '1'], ['b', '66a', '1042']]
            mtotal += 1

            # RELATORIOS
            # Enche vetor com cadeias de modos
            schain = ""
            for trip in mSubPath:
                if trip[1] == "-":
                    # schain += trip[cpspat.index("mode")]
                    pass
                else:
                    schain += trip[cpsptr.index("mode")]
            schain = schain.replace("M","m")
            while schain.lower().count('mm') > 0:    # troca mm por m (nao tem mm na OD)
                schain = schain.lower().replace('mm','m')
            while schain.lower().count('rr') > 0:    # troca rr por r (nao tem rr na OD)
                schain = schain.lower().replace('rr','r')
            schain = schain.replace("w","o")   # descarta as areas dos onibus de outros municipios e trata como somente "o"
            schain = schain.replace("x","o")
            schain = schain.replace("y","o")
            schain = schain.replace("z","o")
            if schain in vchain:   # adiciona o volume na lista de cadeias diferentes
                vchain[schain] += float(mOD[cpviagem.index("vol")].replace(',','.'))  # 1 para numero de caosos
            else:
                vchain[schain] = float(mOD[cpviagem.index("vol")].replace(',','.'))  # 1 para numero de caosos

            # Enche vetor com embarques por estacao metro ou cptm
            sEstac = []
            noEmbAnt=""
            for trip in mSubPath:
                if trip[1] == "-":
                    noEmbAnt = trip[cpspat.index("node")]  # O no de embarque esta no campo node do registro do modo anterior    
                else:
                    if trip[cpsptr.index("mode")] in ["m", "M", "r", "R"]:
                        sEstac.append(noEmbAnt)
                    noEmbAnt = trip[cpsptr.index("node")]  # O no de embarque esta no campo node do registro do modo anterior    
            for fest in sEstac:
                if fest in vestac:   # adiciona o volume na lista de cadeias diferentes
                    vestac[fest] += float(mOD[cpviagem.index("vol")].replace(',','.'))  # 1 para numero de caosos
                else:
                    vestac[fest] = float(mOD[cpviagem.index("vol")].replace(',','.'))  # 1 para numero de caosos

# Grava arquivo de saida com cadeias de modos
with open(arqsai, 'w') as f:
    for item in vchain:
        f.write("{cadeia};{valor}\n".format(cadeia = item, valor = vchain[item]))


# Grava arquivo de saida com embarques nas estacoes
with open(arqsai2, 'w') as f:
    for item in vestac:
        f.write("{estac};{valor}\n".format(estac = item, valor = vestac[item]))

# print("Total: ", mtotal)
# print("Cadeias: ", sorted(vchain.items(), key = lambda kv: (kv[1], kv[0]), reverse = True))

print("programa finalizado. Runtime = ", datetime.now() - start)
