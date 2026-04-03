# -*- coding: cp1252 -*-
"""
Created on Mon Mar 15 17:28:34 2021

@author: egermani
"""

def valduf(qtd, tar, pdu):
    acum=0
    if qtd>30:
        qtd=30
    while qtd>0:
        acum += (tar * 0.95 * (1 - pdu) ** (qtd - 1))
        qtd -= 1
    return acum


import pandas as pd
df = pd.read_csv('C:/Users/egerm/OneDrive - T.T.C. ENGENHARIA DE TRAFEGO E DE TRANSPORTES LTDA/Documentos/TTC/Projetos/CCR_Pedagios/NovaTab/arqsai_emme2.txt', sep=';',index_col=False,encoding='cp1252') 

tar_pdu_tcp = {
            'ARR':[3.83,0.0345,32.8],
            'ARN':[3.83,0.0345,32.8],
            'ARS':[3.83,0.0345,32.8],
            'GUN':[3.83,0.0712,32.8],
            'GUS':[3.83,0.0712,32.8],
            'JAN':[6.93,0.0927,59.4],
            'JAS':[6.93,0.0927,59.4],
            'MCN':[14.49,0.1127,124.11],
            'MCS':[14.49,0.1127,124.11],
            'ITN':[12.42,0.0852,106.38],
            'ITS':[12.42,0.0852,106.38],
            'VGN':[10.2,0.065,69.4],
            'VGS':[10.2,0.065,69.4],
            'VIN':[10.2,0.065,69.4],
            'VIS':[10.2,0.065,69.4]}

#valido apenas para categorias Arrecadação:
eixos_pgt={ 'AUT1':1,
            'CAM2':2,
            'CAM2':2,
            'CAM3':3,
            'CAM3':3,
            'AUT3':1.5,
            'CAM4':4,
            'CAM4':4,
            'AUT4':4,
            'CAM5':5,
            'CAM6':6,
            'CAM6':6,
            'CAM7':7,
            'CAM8':8,
            'CAM9':9,
            'CAM10':10,
            'MOTO':0.5,
            'AUT4':1,
            'CAME':10}

ano_mes = df.loc[:,"ANOMES"].unique()

cat_pgto = df.loc[:,"CATPGT"].unique()

#print(cat_pgto)

is_auto = df['CATPGT'].str.contains('AUT')

#df['eixospgt'] = eixos_pgt[df['CATPGT'].str.slice(0,4)]
#df['eixospgt'] = eixos_pgt[x] for x in df['CATPGT'].str.slice(0,4)

#df['CADEIA']=str(df['ARR'])+"-"+str(df['ARN'])+"-"+str(df['ARS'])+"-"+str(df['GUN'])+"-"+str(df['GUS'])+"-"+str(df['JAN'])+"-"+str(df['JAS'])+"-"+str(df['MCN'])+"-"+str(df['MCS'])+"-"+str(df['ITN'])+"-"+str(df['ITS'])+"-"+str(df['VGN'])+"-"+str(df['VGS'])+"-"+str(df['VIN'])+"-"+str(df['VIS'])
#df['CADEIA']=df['ARR'].str+"-"+df['ARN'].str+"-"+df['ARS'].str+"-"+df['GUN'].str+"-"+df['GUS'].str+"-"+df['JAN'].str+"-"+df['JAS'].str+"-"+df['MCN'].str+"-"+df['MCS'].str+"-"+df['ITN'].str+"-"+df['ITS'].str+"-"+df['VGN'].str+"-"+df['VGS'].str+"-"+df['VIN'].str+"-"+df['VIS'].str
df['CADEIA']=df['ARR'].astype(str)+"-"+df['ARN'].astype(str)+"-"+df['ARS'].astype(str)+"-"+df['GUN'].astype(str)+"-"+df['GUS'].astype(str)+"-"+df['JAN'].astype(str)+"-"+df['JAS'].astype(str)+"-"+df['MCN'].astype(str)+"-"+df['MCS'].astype(str)+"-"+df['ITN'].astype(str)+"-"+df['ITS'].astype(str)+"-"+df['VGN'].astype(str)+"-"+df['VGS'].astype(str)+"-"+df['VIN'].astype(str)+"-"+df['VIS'].astype(str)


print("enche coluna Atravessamentos")
df['ATRAVESSAMENTOS'] = df.iloc[:, 2:17].sum(axis=1)
print("enche coluna Freq_min")
df['FREQ_MIN'] = df[df.iloc[:, 2:17]>0].min(axis=1)
print("enche coluna Freq_max")
df['FREQ_MAX'] = df[df.iloc[:, 2:17]>0].max(axis=1)


#print("enche colunas custo real")
#df['custo_tt']=  (df.iloc[:, 2:17] * [tar_pdu_tcp[j][0] * df['eixospgt'] for j in df.iloc[:, 2:17].columns]).sum(axis=1)
#df['custo_tt']=  (df.iloc[:, 2:17] * [tar_pdu_tcp[j][0] for j in df.iloc[:, 2:17].columns]).sum(axis=1)

print("enche coluna dist real")
df['DIST_TT']=  (df.iloc[:, 2:17] * [tar_pdu_tcp[j][2] for j in df.iloc[:, 2:17].columns]).sum(axis=1)
df['DIST_UT']=  ((df.iloc[:, 2:17]>0) * [tar_pdu_tcp[j][2] for j in df.iloc[:, 2:17].columns]).sum(axis=1)

'''
print("enche coluna custo DUF")

pracas_r = []
pracas_d = []
for col in tar_pdu_tcp:
    novacolunar = col+"_ATU"
    novacolunad = col+"_DUF"
    df[novacolunar]=df[col]*tar_pdu_tcp[col][0]
    #df[novacolunad]=df[col].apply(valduf , args=(tar_pdu_tcp[col][0],tar_pdu_tcp[col][1]))
    df.loc[is_auto,novacolunad] = df.loc[is_auto,col].apply(valduf , args=(tar_pdu_tcp[col][0],tar_pdu_tcp[col][1]))
    df.loc[~is_auto,novacolunad]=df.loc[~is_auto,novacolunar]*0.95

df['CUSTO_TT']=df[[sub + '_ATU' for sub in tar_pdu_tcp]].sum(axis=1)
df['CUSTO_DUF_TT'] = df[[sub + '_DUF' for sub in tar_pdu_tcp]].sum(axis=1)

#dftmp = df.iloc[:, 2:17]
#for col in tar_pdu_tcp:
#    dftmp.loc[is_auto,col] = dftmp.loc[is_auto,col].apply(valduf , args=(tar_pdu_tcp[col][0],tar_pdu_tcp[col][1]))
#df['custo_duf_tt'] = dftmp.sum(axis=1)
#df.loc[~is_auto,'custo_duf_tt']=df.loc[~is_auto,'custo_tt']*0.95

#print(df.iloc[:15,:])

a=df["CUSTO_DUF_TT"].sum()
b=df["CUSTO_TT"].sum()

#Multiplica custos pelo número de eixos
for eixo in eixos_pgt:
    df.loc[df['CATPGT'].str.slice(0,4)==eixo,'CUSTO_TT'] *= eixos_pgt[eixo]
    df.loc[df['CATPGT'].str.slice(0,4)==eixo,'CUSTO_DUF_TT'] *= eixos_pgt[eixo]
'''

# grava df em disco.
df.to_csv('C:/Users/egerm/OneDrive - T.T.C. ENGENHARIA DE TRAFEGO E DE TRANSPORTES LTDA/Documentos/TTC/Projetos/CCR_Pedagios/NovaTab/arqsai_emme2_tab.txt', sep=';', encoding='cp1252')


#print("prints")


#print(a, b, a/b)

#print(df.head())

#pivot1 = pd.pivot_table(df, index="ANOMES", values=["custo_tt","custo_duf_tt"], aggfunc="sum", margins=True)

#graph1 = pivot1.plot(xticks=df.index)
#print(pivot1)

'''
ANÁLISES
Separar a demanda em dois grupos (Auto e Comerciais) e três formas de pagamento (AVI, Não AVI e Não pagamento (gratuidades, evasão, etc))


Migração atual (expontânea) para o AVI
- Cadeias por % de forma de pagamento por praça (AVI vs Não AVI exceto gratuidades, evasão, etc.)
- gráfico frequencia vs distância da viagem por praça
- boxplot da distância por tipo de pagamento e por praça e por mês
- histograma da distância ponderado pela frequencia, por mês e forma de pagamento

Análises potencialidades do AVI
- Custo atual vs custo DUF (autos, se todos aderirem) e AVI (Cam, se todos aderirem) por praça e por mês
- Delta benefício valor da tarifa por praça
- Analisar o delta benefíco daqueles que já usam AVI, que migraram só pela comodidade. Esse delta foi ignorado na decisão. Ver qual o "mercado" para aqueles que não migraram ainda, de acordo com seu delta.

Cadeias para simulação na rede
- grafico abc de cadeias por mês e tipo de pagamento
- grafico abc de cadeias por mês
- Comparar as cadeias ao long dos meses para ver sazonalidade.
- Para X% da demanda de atravessamentos, as cadeias mudam muito?
- Verificar para fim de modelagem, quais cadeias podem ser agrupadas (mesmo valor de tarifa) e quantas categorias seriam necessárias
- Ver como reduzir essas categorias, mesmo com uma perda de precisão da representação da tarifa.


Curiosidades
- Evasão por praça


'''




