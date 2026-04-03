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

if not "DATA_PLACA_CAT" in colecao.index_information():    #se nao tiver o indice, cria.
    print("Cria indice Date: ", str(timedelta(seconds=time() - tempo0)))
    result = colecao.create_index([('Date', 1),('NOPLACA_ANON', 1),('ct_DCCATEGORIA', 1)], name="DATA_PLACA_CAT", unique=False)

#for j in colecao.index_information():
#    print(j)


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

tupDatas = ('^2019-02-01',
			'^2019-02-02',
			'^2019-02-03',
			'^2019-02-04',
			'^2019-02-05',
			'^2019-02-06',
			'^2019-02-07',
			'^2019-02-08',
			'^2019-02-09',
			'^2019-02-10',
			'^2019-02-11',
			'^2019-02-12',
			'^2019-02-13',
			'^2019-02-14',
			'^2019-02-15',
			'^2019-02-16',
			'^2019-02-17',
			'^2019-02-18',
			'^2019-02-19',
			'^2019-02-20',
			'^2019-02-21',
			'^2019-02-22',
			'^2019-02-23',
			'^2019-02-24',
			'^2019-02-25',
			'^2019-02-26',
			'^2019-02-27',
			'^2019-02-28',
			'^2019-03-01',
			'^2019-03-02',
			'^2019-03-03',
			'^2019-03-04',
			'^2019-03-05',
			'^2019-03-06',
			'^2019-03-07',
			'^2019-03-08',
			'^2019-03-09',
			'^2019-03-10',
			'^2019-03-11',
			'^2019-03-12',
			'^2019-03-13',
			'^2019-03-14',
			'^2019-03-15',
			'^2019-03-16',
			'^2019-03-17',
			'^2019-03-18',
			'^2019-03-19',
			'^2019-03-20',
			'^2019-03-21',
			'^2019-03-22',
			'^2019-03-23',
			'^2019-03-24',
			'^2019-03-25',
			'^2019-03-26',
			'^2019-03-27',
			'^2019-03-28',
			'^2019-03-29',
			'^2019-03-30',
			'^2019-03-31',
			'^2019-04-01',
			'^2019-04-02',
			'^2019-04-03',
			'^2019-04-04',
			'^2019-04-05',
			'^2019-04-06',
			'^2019-04-07',
			'^2019-04-08',
			'^2019-04-09',
			'^2019-04-10',
			'^2019-04-11',
			'^2019-04-12',
			'^2019-04-13',
			'^2019-04-14',
			'^2019-04-15',
			'^2019-04-16',
			'^2019-04-17',
			'^2019-04-18',
			'^2019-04-19',
			'^2019-04-20',
			'^2019-04-21',
			'^2019-04-22',
			'^2019-04-23',
			'^2019-04-24',
			'^2019-04-25',
			'^2019-04-26',
			'^2019-04-27',
			'^2019-04-28',
			'^2019-04-29',
			'^2019-04-30',
			'^2019-05-01',
			'^2019-05-02',
			'^2019-05-03',
			'^2019-05-04',
			'^2019-05-05',
			'^2019-05-06',
			'^2019-05-07',
			'^2019-05-08',
			'^2019-05-09',
			'^2019-05-10',
			'^2019-05-11',
			'^2019-05-12',
			'^2019-05-13',
			'^2019-05-14',
			'^2019-05-15',
			'^2019-05-16',
			'^2019-05-17',
			'^2019-05-18',
			'^2019-05-19',
			'^2019-05-20',
			'^2019-05-21',
			'^2019-05-22',
			'^2019-05-23',
			'^2019-05-24',
			'^2019-05-25',
			'^2019-05-26',
			'^2019-05-27',
			'^2019-05-28',
			'^2019-05-29',
			'^2019-05-30',
			'^2019-05-31',
			'^2019-06-01',
			'^2019-06-02',
			'^2019-06-03',
			'^2019-06-04',
			'^2019-06-05',
			'^2019-06-06',
			'^2019-06-07',
			'^2019-06-08',
			'^2019-06-09',
			'^2019-06-10',
			'^2019-06-11',
			'^2019-06-12',
			'^2019-06-13',
			'^2019-06-14',
			'^2019-06-15',
			'^2019-06-16',
			'^2019-06-17',
			'^2019-06-18',
			'^2019-06-19',
			'^2019-06-20',
			'^2019-06-21',
			'^2019-06-22',
			'^2019-06-23',
			'^2019-06-24',
			'^2019-06-25',
			'^2019-06-26',
			'^2019-06-27',
			'^2019-06-28',
			'^2019-06-29',
			'^2019-06-30',
			'^2019-07-01',
			'^2019-07-02',
			'^2019-07-03',
			'^2019-07-04',
			'^2019-07-05',
			'^2019-07-06',
			'^2019-07-07',
			'^2019-07-08',
			'^2019-07-09',
			'^2019-07-10',
			'^2019-07-11',
			'^2019-07-12',
			'^2019-07-13',
			'^2019-07-14',
			'^2019-07-15',
			'^2019-07-16',
			'^2019-07-17',
			'^2019-07-18',
			'^2019-07-19',
			'^2019-07-20',
			'^2019-07-21',
			'^2019-07-22',
			'^2019-07-23',
			'^2019-07-24',
			'^2019-07-25',
			'^2019-07-26',
			'^2019-07-27',
			'^2019-07-28',
			'^2019-07-29',
			'^2019-07-30',
			'^2019-07-31',
			'^2019-08-01',
			'^2019-08-02',
			'^2019-08-03',
			'^2019-08-04',
			'^2019-08-05',
			'^2019-08-06',
			'^2019-08-07',
			'^2019-08-08',
			'^2019-08-09',
			'^2019-08-10',
			'^2019-08-11',
			'^2019-08-12',
			'^2019-08-13',
			'^2019-08-14',
			'^2019-08-15',
			'^2019-08-16',
			'^2019-08-17',
			'^2019-08-18',
			'^2019-08-19',
			'^2019-08-20',
			'^2019-08-21',
			'^2019-08-22',
			'^2019-08-23',
			'^2019-08-24',
			'^2019-08-25',
			'^2019-08-26',
			'^2019-08-27',
			'^2019-08-28',
			'^2019-08-29',
			'^2019-08-30',
			'^2019-08-31',
			'^2019-09-01',
			'^2019-09-02',
			'^2019-09-03',
			'^2019-09-04',
			'^2019-09-05',
			'^2019-09-06',
			'^2019-09-07',
			'^2019-09-08',
			'^2019-09-09',
			'^2019-09-10',
			'^2019-09-11',
			'^2019-09-12',
			'^2019-09-13',
			'^2019-09-14',
			'^2019-09-15',
			'^2019-09-16',
			'^2019-09-17',
			'^2019-09-18',
			'^2019-09-19',
			'^2019-09-20',
			'^2019-09-21',
			'^2019-09-22',
			'^2019-09-23',
			'^2019-09-24',
			'^2019-09-25',
			'^2019-09-26',
			'^2019-09-27',
			'^2019-09-28',
			'^2019-09-29',
			'^2019-09-30',
			'^2019-10-01',
			'^2019-10-02',
			'^2019-10-03',
			'^2019-10-04',
			'^2019-10-05',
			'^2019-10-06',
			'^2019-10-07',
			'^2019-10-08',
			'^2019-10-09',
			'^2019-10-10',
			'^2019-10-11',
			'^2019-10-12',
			'^2019-10-13',
			'^2019-10-14',
			'^2019-10-15',
			'^2019-10-16',
			'^2019-10-17',
			'^2019-10-18',
			'^2019-10-19',
			'^2019-10-20',
			'^2019-10-21',
			'^2019-10-22',
			'^2019-10-23',
			'^2019-10-24',
			'^2019-10-25',
			'^2019-10-26',
			'^2019-10-27',
			'^2019-10-28',
			'^2019-10-29',
			'^2019-10-30',
			'^2019-10-31',
			'^2019-11-01',
			'^2019-11-02',
			'^2019-11-03',
			'^2019-11-04',
			'^2019-11-05',
			'^2019-11-06',
			'^2019-11-07',
			'^2019-11-08',
			'^2019-11-09',
			'^2019-11-10',
			'^2019-11-11',
			'^2019-11-12',
			'^2019-11-13',
			'^2019-11-14',
			'^2019-11-15',
			'^2019-11-16',
			'^2019-11-17',
			'^2019-11-18',
			'^2019-11-19',
			'^2019-11-20',
			'^2019-11-21',
			'^2019-11-22',
			'^2019-11-23',
			'^2019-11-24',
			'^2019-11-25',
			'^2019-11-26',
			'^2019-11-27',
			'^2019-11-28',
			'^2019-11-29',
			'^2019-11-30',
			'^2019-12-01',
			'^2019-12-02',
			'^2019-12-03',
			'^2019-12-04',
			'^2019-12-05',
			'^2019-12-06',
			'^2019-12-07',
			'^2019-12-08',
			'^2019-12-09',
			'^2019-12-10',
			'^2019-12-11',
			'^2019-12-12',
			'^2019-12-13',
			'^2019-12-14',
			'^2019-12-15',
			'^2019-12-16',
			'^2019-12-17',
			'^2019-12-18',
			'^2019-12-19',
			'^2019-12-20',
			'^2019-12-21',
			'^2019-12-22',
			'^2019-12-23',
			'^2019-12-24',
			'^2019-12-25',
			'^2019-12-26',
			'^2019-12-27',
			'^2019-12-28',
			'^2019-12-29',
			'^2019-12-30',
			'^2019-12-31',
			'^2020-01-01',
			'^2020-01-02',
			'^2020-01-03',
			'^2020-01-04',
			'^2020-01-05',
			'^2020-01-06',
			'^2020-01-07',
			'^2020-01-08',
			'^2020-01-09',
			'^2020-01-10',
			'^2020-01-11',
			'^2020-01-12',
			'^2020-01-13',
			'^2020-01-14',
			'^2020-01-15',
			'^2020-01-16',
			'^2020-01-17',
			'^2020-01-18',
			'^2020-01-19',
			'^2020-01-20',
			'^2020-01-21',
			'^2020-01-22',
			'^2020-01-23',
			'^2020-01-24',
			'^2020-01-25',
			'^2020-01-26',
			'^2020-01-27',
			'^2020-01-28',
			'^2020-01-29',
			'^2020-01-30',
			'^2020-01-31')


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
#arqsai.write('ANOMES;CATPGT;ARR;ARN;ARS;GUN;GUS;JAN;JAS;MCN;MCS;ITN;ITS;VGN;VGS;VIN;VIS;VIAGENS\n')

#for mesatu in tupDatas:

dCadeias = {}
vTipoVeic = []
vFormaPgt = []

#print("Mês corrente: ", mesatu)
print("Busca no banco de dados: ", str(timedelta(seconds=time() - tempo0)))
#print("Data: ",mesatu)
#myquery = {"Date": {"$regex":mesatu}}
#myquery = {"Date": mesatu}

   
#iterador = iter(colecao.find(myquery).sort('NOPLACA_ANON'))
#iterador = iter(colecao.find({"Date": {"$regex":"^2019-02-"}}).distinct('NOPLACA_ANON'))  # Deu erro Distict too big
#iterador = colecao.aggregate([{"$match":{"Date": {"$regex":"^2019-02-"}}},{"$group":{"_id":"$g.NOPLACA_ANON"}}])


# Mes
'''
iterador = colecao.aggregate(pipeline=[
{"$match":{"Date":{"$regex":"^2019-02-"}}},
{"$group":{"_id":{"placadd":"$NOPLACA_ANON"}, "catdd":{"$first":"$ct_DCCATEGORIA"}}},
{"$group":{"_id":{"catddtot":{"$max":"$catdd"}},"count":{"$sum":1}}}
], allowDiskUse= True )
'''

arqsai.write('CATEGORIA;VIAGENS\n')

for mesatu in tupDatas:
    # Dia
    iterador = colecao.aggregate(pipeline=[
    {"$match":{"Date":{"$regex":mesatu}}},
    {"$group":{"_id":{"placadd":"$NOPLACA_ANON"}, "catdd":{"$first":"$ct_DCCATEGORIA"}}},
    {"$group":{"_id":{"catddtot":{"$max":"$catdd"}},"count":{"$sum":1}}}
    ], allowDiskUse= True )
   
    dist = next(iterador, False)
    resul={}
    while dist:
        catatu = tv_emme[dist['_id']['catddtot']]
        quantd = dist['count']
        if catatu not in resul:
            resul[catatu] = quantd
        else:
            resul[catatu] += quantd
        dist = next(iterador, False)
     
    for j in sorted(resul):
        arqsai.write(j+";"+str(resul[j]) +";")

    arqsai.write("\n")

'''    
for j in iterador:
    print(j)

#print(iterador["result"])
'''
'''print("Tabula dados na memória: ", str(timedelta(seconds=time() - tempo0)))
# print(jj)
while dist:
    placaatu = dist['NOPLACA_ANON']
    tipoveic = dist['ct_DCCATEGORIA']
    formapgt = dist['DCTPPAGTO']
    #print("Placa atual: ", placaatu)
    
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
'''
arqsai.close()
print("FIM DA EXECUÇÃO. Tempo total de processamento: ", str(timedelta(seconds=time() - tempo0)))
