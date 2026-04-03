#!/usr/bin/env python3 
# -*- coding: utf-8 -*- 

'''
 Script para tirar dados de embarques e desembarques nas linhas de trilhos da RMSP a partir de arquivo PATH DETAILS de análise da alocacao do transporte coletivo.
 O PATH DETAILS deve ser tirado SEM NENHUMA ANÁLISE NO "Items for OD pairs"
 Ao final, sera gerado um arquivo csv com a seguinte estrutura:

Formato do arquivo de saida:
------------------------------------------------------------------------------------------------------------------------
     |             EMBARQUES (transferencia DE)               |          DESEMBARQUES  (transferencia PARA)            |
     |--------------------------------------------------------|--------------------------------------------------------|
 NO  |     |      SENTIDO 3     |       SENTIDO 4    | ONIBUS |     |      SENTIDO 3     |      SENTIDO 4     | ONIBUS |  
     |     |--------------------------------------------------|     |--------------------------------------------------|
     |  0  | 1   2   3   ... 20 | 1   2   3   ... 20 |        |  0  | 1   2   3   ... 20 | 1   2   3   ... 20 |        |
-----|-----|--------------------|--------------------|--------|-----|--------------------|--------------------|--------|
'''

import shlex
from datetime import datetime

def main(): 

    start = datetime.now()

    arqpd = "D:/TTC/ProjetosAtivos/Metr05-SomenteBackupNAOUSAR/PathDetails/PD01"
    arqsai = "D:/TTC/ProjetosAtivos/Metr05-SomenteBackupNAOUSAR/PathDetails/PDresul01.txt"

    c1ok, c2ok, c3ok = False, False, False
    with open(arqpd) as f:
        vchain = {}  # dicionario para guardar resultados no formato: cadeia:[demanda]
        vestac = {}  # dicionario para guardar resultados no formato: estacao:[demanda]
        dresultado={}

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
                
                #for trip in mSubPath:
                modoant=['',0]
                noant=''
                estacant=''
                mvolume=float(mOD[cpviagem.index("vol")].replace(',','.'))
                qtdlin = 20 #quantidade de linhas de metro+cptm (para dimensionar vetor de saida)
                qtddim = (2+(qtdlin*2))*2 #qutidade de colunas no vetor resultado (#linhas * 2 sentidos + lindeiro + Onibus)*2 (emb e desemb)
                
                #Embarques
                for trip in mSubPath:
                    if trip[0] in ('m','M','r','R'):
                        #se nao tem o no da estacao no dicionario, cria
                        if not noant in dresultado:
                            dresultado[noant] = [0]*qtddim
                        #se nao tem embarques em outros modos anteriormente, escreve no campo lindeiro
                        if not modoant[0]:
                            #    #escreve no Metro/CPTM lindeiro
                            dresultado[noant][0] += mvolume
                        else:
                            if modoant[0] in ('m','M','r','R'):
                                #escreve transferencia Metro/Cptm + numero da linha
                                # determina o item da lista que vai guardar o resultado (sentido 3 ou 4 no primeiro digito, linha no digito 2 e 3)
                                coluna = int(modoant[1][1:3])+(qtdlin*(modoant[1][0]=='4'))
                                dresultado[noant][coluna] += mvolume
                            else:
                                #escreve onibus na ultima coluna
                                dresultado[noant][qtdlin*2+1] += mvolume
                        modoant=[trip[0],trip[2][:3]]
                    elif trip[0] not in ('p','P'):
                        modoant=[trip[0],0]
                    noant=trip[2]

                #Desembarques
                modoant=['',0]  #modo, no
                noant=''
                estacant=''
                for trip in mSubPath:
                    if trip[0] in ('m','M','r','R'):
                        #se nao tem o no da estacao no dicionario, cria
                        if not trip[2] in dresultado:
                            dresultado[trip[2]] = [0]*qtddim
                        #se nao tem desembarques em outros modos anteriormente, guarda para ver se vai ter
                        if not modoant[0]:
                            # guarda par ver se vai ter outro modo trilho, para entao ver em que coluna gravar.
                            modoant=[trip[0],trip[2]]
                        else:
                            #Se ja veio de transferencia, grava no resultado e atualiza o modoant
                            if modoant[0] in ('m','M','r','R'):
                                #escreve transferencia Metro/Cptm + numero da linha
                                # determina o item da lista que vai guardar o resultado (sentido 3 ou 4 no primeiro digito, linha no digito 2 e 3)
                                coluna = int(noant[1:3])+(qtdlin*(2+(noant[0]=='4'))+2)
                                dresultado[modoant[1]][coluna] += mvolume
                        modoant=[trip[0],trip[2]]
                    elif (trip[0] not in ('p','P')) and modoant[0]:
                        #escreve onibus na ultima coluna
                        dresultado[modoant[1]][-1] += mvolume
                        modoant=['',0]
                    noant=trip[2]
                if modoant[0]:
                    coluna = (qtdlin*2+2)
                    dresultado[modoant[1]][coluna] += mvolume
                    

    # Grava arquivo de saida com cadeias de modos

    '''
    '''


    with open(arqsai, 'w') as f:
        for item in dresultado:
            #f.write("{no};{valor}\n".format(no = item, valor = dresultado[item]))
            f.write(item)
            for valor in dresultado[item]:
                f.write(";"+str(valor))
            f.write("\n")
         
    print("programa finalizado. Runtime = ", datetime.now() - start)

if __name__ == "__main__": 
	main() 