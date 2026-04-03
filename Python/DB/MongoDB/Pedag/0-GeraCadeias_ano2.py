# comando para ligar o seervidor MongoDB: mongod --dbpath="C:/Users/egerm/OneDrive - T.T.C. ENGENHARIA DE TRAFEGO E DE TRANSPORTES LTDA/Documentos/TTC/Projetos/CCR_Pedagios/data/db"

from pymongo import MongoClient
from time import time
from datetime import timedelta


tempo0 = time()
print("inicio da execução: ")

cliente = MongoClient('localhost', 27017)
db = cliente['CCR']
colecao = db.pedag

if not "NOPLACA_ANON_1" in colecao.index_information():    #se nao tiver o indice, cria.
    print("Cria indice Placa: ", str(timedelta(seconds=time() - tempo0)))
    result = colecao.create_index([('NOPLACA_ANON', 1)], unique=False)

if not "DATE_1" in colecao.index_information():    #se nao tiver o indice, cria.
    print("Cria indice Date: ", str(timedelta(seconds=time() - tempo0)))
    result = colecao.create_index([('Date', 1)], unique=False)

dicPracas={"Arujá Norte":["ARN",1],
"Arujá Rodoanel":["ARR",0],
"Arujá Sul":["ARS",2],
"Guararema Norte":["GUN",3],
"Guararema Sul":["GUS",4],
"Itatiaia Norte":["ITN",9],
"Itatiaia Sul":["ITS",10],
"Jacareí  Norte":["JAN",5],
"Jacareí  Sul":["JAS",6],
"Moreira Cesar  Norte":["MCN",7],
"Moreira Cesar Sul":["MCS",8],
"V. Graça Norte":["VGN",11],
"V. Graça Sul":["VGS",12],
"Viuvinha Norte":["VIN",13],
"Viuvinha Sul":["VIS",14]}

tupDatas = ('^2019-02-',
            '^2019-03-',
            '^2019-04-',
            '^2019-05-',
            '^2019-06-',
            '^2019-07-',
            '^2019-08-',
            '^2019-09-',
            '^2019-10-',
            '^2019-11-',
            '^2019-12-',
            '^2020-01-',
            )

f_pagto = {'Cartão Crédito':'MAN',
           'Cartão Debito':'MAN',
           'Cheque':'MAN',
           'DBTRANS':'MAN',
           'Dinheiro':'MAN',
           'Isento':'NPG',
           'SEP':'MAN',
           'Via Fácil':'AVI',
           'Violação':'NPG',
           'Visa Vale':'MAN'}


tv_emme = {'AUTO':'AUTO',
            '2D':'CLEV',
            '2O':'CLEV',
            '3D':'CLEV',
            '3O':'CLEV',
            '3S':'AUTO',
            '4D':'CPES',
            '4O':'CPES',
            '4S':'AUTO',
            '5D':'CPES',
            '6D':'CPES',
            '6O':'CPES',
            '7D':'CPES',
            '8D':'CPES',
            '9D':'CPES',
            '10D':'CPES',
            'Moto':'MOTO',
            'AUTO ESP':'AUTO',
            'ESPECIAL':'CPES'}


tv_arrec = {'AUTO':'AUT1',
            '2D':'CAM2',
            '2O':'CAM2',
            '3D':'CAM3',
            '3O':'CAM3',
            '3S':'AUT3',
            '4D':'CAM4',
            '4O':'CAM4',
            '4S':'AUT4',
            '5D':'CAM5',
            '6D':'CAM6',
            '6O':'CAM6',
            '7D':'CAM7',
            '8D':'CAM8',
            '9D':'CAM9',
            '10D':'CAM0',
            'Moto':'MOTO',
            'AUTO ESP':'AUT4',
            'ESPECIAL':'CAME'}
                
#tupDatas = ('^2019-')   #Esse não deu certo, demorou muito pra rodar (várias horas) e parei

dicCampos={0:"NMFANTASIA",1:"S1_NMFANT",2:"S2_NMFANT",3:"S3_NMFANT",4:"S4_NMFANT",5:"S5_NMFANT",6:"S6_NMFANT",7:"S7_NMFANT",8:"S8_NMFANT",9:"S9_NMFANT",10:"S10_NMFANT",11:"S11_NMFANT",12:"S12_NMFANT"}

arqsai = open('C:/Users/egerm/OneDrive - T.T.C. ENGENHARIA DE TRAFEGO E DE TRANSPORTES LTDA/Documentos/TTC/Projetos/CCR_Pedagios/NovaTab/arqsai.txt', 'w')
arqsai.write('ANOMES;CATPGT;ARR;ARN;ARS;GUN;GUS;JAN;JAS;MCN;MCS;ITN;ITS;VGN;VGS;VIN;VIS;VIAGENS\n')

#for mesatu in tupDatas:

dCadeias = {}
vTipoVeic = []
vFormaPgt = []

#print("Mês corrente: ", mesatu)
print("Busca no banco de dados: ", str(timedelta(seconds=time() - tempo0)))

#myquery = {"Date": {"$regex":mesatu}}
myquery = {"Date": {"$gte":"2019-02-01","$lte":"2020-01-31"}}


#for dist in colecao.find(myquery).limit(1000):
#for p in colecao.find(myquery).sort('NOPLACA_ANON').limit(10):
#    print(p['NMFANTASIA'])
#{allowDiskUse: true}print(colecao.count_documents(myquery))
iterador = iter(colecao.find(myquery).sort('NOPLACA_ANON'))
dist = next(iterador, False)

print("Tabula dados na memória: ", str(timedelta(seconds=time() - tempo0)))
# print(jj)
while dist:
    placaatu = dist['NOPLACA_ANON']
    tipoveic = dist['ct_DCCATEGORIA']
    formapgt = dist['DCTPPAGTO']
    
    ####### trocar essas linhas dependendo do tipo de categoria a ser criada (Emme / Arrecadação)
    #veic_pgto = tv_emme[tipoveic]+"-"+f_pagto[formapgt]   #Gera categorias de agrupamento de cadeias - cat. Emme
    veic_pgto = tv_emme[tipoveic]                          #Gera categorias de agrupamento de cadeias - cat. Emme sem forma de pagamento
    #veic_pgto = tv_arrec[tipoveic]+"-"+f_pagto[formapgt]   #Gera categorias de agrupamento de cadeias - cat. Arrecadacao
    #######
    
    vCadeia = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    while dist and dist['NOPLACA_ANON'] == placaatu:
        for j in range(13):
            if dist[dicCampos[j]]:
                vCadeia[dicPracas[dist[dicCampos[j]]][1]] += 1
        # print(dist)
        # print(vCadeia)
        dist = next(iterador, False)
    
    # print(dCadeias)
    if veic_pgto not in dCadeias:
        dCadeias[veic_pgto] = [[vCadeia], [1]]
    else:
        if vCadeia not in dCadeias[veic_pgto][0]:
            dCadeias[veic_pgto][0].append(vCadeia)
            dCadeias[veic_pgto][1].append(1)
        else:
            dCadeias[veic_pgto][1][dCadeias[veic_pgto][0].index(vCadeia)] += 1

print("Grava em disco: ", str(timedelta(seconds=time() - tempo0)))
for tipov in dCadeias:
    #arqsai.write(tipov + "\n")
    for cad in range(len(dCadeias[tipov][0])):
    # print(j, dCadeias[j])
        arqsai.write(mesatu+";"+tipov + ";")
        for praca in range(len(dCadeias[tipov][0][cad])):
            arqsai.write(str(dCadeias[tipov][0][cad][praca]) + ";")
            # print(dCadeias[j][0][cnt])
        arqsai.write(str(dCadeias[tipov][1][cad]) + "\n")

arqsai.close()
print("FIM DA EXECUÇÃO. Tempo total de processamento: ", str(timedelta(seconds=time() - tempo0)))
