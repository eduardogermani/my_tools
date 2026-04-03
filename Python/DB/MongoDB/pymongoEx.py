from pymongo import MongoClient
from time import time

tempo0 = time()

arqsai = open('C:/Users/eduardo.germani/Desktop/CCR_Pedagios/arqsai.txt', 'w')

cliente = MongoClient('localhost', 27017)
db = cliente['CCR']
colecao = db.pedag

#result = db.profiles.create_index([('NOPLACA_ANON', 1)], unique=False)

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

dicCampos={1:"S1_NMFANT",2:"S2_NMFANT",3:"S3_NMFANT",4:"S4_NMFANT",5:"S5_NMFANT",6:"S6_NMFANT",7:"S7_NMFANT",8:"S8_NMFANT",9:"S9_NMFANT",10:"S10_NMFANT",11:"S11_NMFANT",12:"S12_NMFANT"}

# print(colecao.find_one())

# determinar universo de pracas
#for dist in colecao.find().distinct('DCTPPAGTO'):
#    arqsai.write(dist + "\n")

# determinar universo de datas
for dist in colecao.find().distinct('Date'):
    arqsai.write(dist + "\n")

# determinar universo de placas
'''for dist in colecao.find().distinct('NOPLACA_ANON'):
    arqsai.write(dist + "\n")'''
'''
# Seleciona elementos dentro da faixa de datas
myquery = {"Date": {"$regex":'^2019-09-1'}}
#for dist in colecao.find(myquery).limit(1000):
for dist in colecao.find(myquery).sort('NOPLACA_ANON'):  ### construir um iterator ao inves de for
    #print(dist)
    #print(dist['Date'], dist['NOPLACA_ANON'])
    placaatu = dist['NOPLACA_ANON']
    vCadeia=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    print(dist)
    while dist['NOPLACA_ANON'] == placaatu:
        for j in range(1,13):
            if dist[dicCampos[j]]:
                vCadeia[dicPracas[dist[dicCampos[j]]][1]]+=1
            print(vCadeia)
        next(dist,"acabou")
        if dist=="acabou":
            break
    print(placaatu,vCadeia)
#myquery = {"NOPLACA_ANON": '3911664615b42484c2e833c3327eac6b59b1d65faf2271ac0e9a06f2b226477c'}
#print(colecao.find(myquery).count())
#for dist in colecao.find(myquery):
#    print(dist['Date'], dist['NOPLACA_ANON'])
#    arqsai.write(dist + "\n")
'''
arqsai.close()
print("Tempo de execucao: ", time() - tempo0, " segundos")
