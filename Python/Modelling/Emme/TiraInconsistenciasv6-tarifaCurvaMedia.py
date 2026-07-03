'''Script que le os arquivos csv da pasta que sao matrizes traversal da ferrovia no formato do Emme e elimina as linhas que a origem é uma saída e o destino é uma entrada.
    As entradas estão marcadas com final 0 e as saidas com final 5'''

from glob import glob 
from tqdm import tqdm
import pandas as pd
import os
import warnings
from pandas.errors import PerformanceWarning

warnings.simplefilter(action='ignore', category=PerformanceWarning)

# **************************
# Usar qual curva de frete?
curva_frete = 'MEDIA' #ou 'ANTT','SAFF','PNL','SAFF2', 'MEDIA'
corr_dist = 1.11  #fator de correção da distancia. Usar 1 para sem correção


def calcula_tarifa_ANTT(grupo_prod,dist):
    # parametros: intercepto, 0_500, 501_1000, 1001_2000, 2001+
    eq = {
        'GSA': [35.55,0.173,0.152,0.130,0.086],
        'GSM': [25.46,0.137,0.120,0.103,0.069],
        'OGSM':[25.46,0.149,0.131,0.112,0.075],
        'GL':  [32.13,0.155,0.136,0.116,0.077],
        'CGC': [53.58,0.105,0.092,0.079,0.052],
        'CGNC':[27.84,0.126,0.110,0.095,0.063]
    }
    if grupo_prod in ['GSA','GSM','OGSM','GL','CGNC']:
        return (eq[grupo_prod][0]+
            min(dist,500)*eq[grupo_prod][1]+
            min(max(dist-500,0),1000)*eq[grupo_prod][2]+
            min(max(dist-1000,0),2000)*eq[grupo_prod][3]+
            max(dist-2000,0)*eq[grupo_prod][4])
    elif grupo_prod in ['CGC']:
        return 15
    else:
        return 8.163 #8.85

def calcula_tarifa_SAFF(grupo_prod,dist):
    # parametros: intercepto, 0_500, 501_1000, 1001_2000, 2001+
    eq = {
        'GSA':[0,0.1279],
        'GSM':[20.651,0.0756],
        'OGSM':[32,0.0894],
        'GL':[32,0.0894],
        'CGC':[11.319,1.8405],
        'CGNC':[20.165,0.1178]
    }
    if grupo_prod in ['GSA','GSM','OGSM','GL','CGNC']:
        return (eq[grupo_prod][0]+(dist*eq[grupo_prod][1]))   #*1.734823503
    elif grupo_prod in ['CGC']:
        return 15
    else:
        return 8.85*0.922381061

def calcula_tarifa_SAFF2(grupo_prod,dist):
    # parametros: intercepto, 0_500, 501_1000, 1001_2000, 2001+
    eq = {
        'GSA':[0,0.0404],
        'GSM':[16.625,0.0736],
        'OGSM':[0,0.108],
        'GL':[32,0.0679],
        'CGC':[67.772,2.2614],
        'CGNC':[22.84,0.0699]
    }
    if grupo_prod in ['GSA','GSM','OGSM','GL','CGNC']:
        return (eq[grupo_prod][0]+(dist*eq[grupo_prod][1]))   #*1.734823503
    elif grupo_prod in ['CGC']:
        return 15
    else:
        return 8.85*0.922381061

def calcula_tarifa_PNL(grupo_prod,dist):
    fat_IPCA = 1.453506292
    eq = {
        'GSA':[0,0.0811],
        'GSM':[6.3484,0.0698],
        'OGSM':[11.6296,0.0597],
        'GL':[0,0.1021],
        'CGC':[0,0.0586],
        'CGNC':[11.943,0.0546]
    }
    if grupo_prod in ['GSA','GSM','OGSM','GL','CGNC']:
        return (eq[grupo_prod][0]+(dist*eq[grupo_prod][1]))*fat_IPCA

    elif grupo_prod in ['CGC']:
        return 15
    else:
        return 8.85*0.922381061

def calcula_tarifa_Media(grupo_prod,dist):
    #Grupo:[Intercepto,Coeficiente]
    eq = {
        'GSA':[0,0.12288968],
        'GSM':[20.22433272,0.099033442],
        'OGSM':[26.71865873,0.102215707],
        'GL':[23.39393791,0.124440377],
        'CGC':[28.83817198,0.088508401],
        'CGNC':	[23.43053845,0.102482614]
         }
    if grupo_prod in ['GSA','GSM','OGSM','GL','CGNC']:
        return (eq[grupo_prod][0]+(dist*eq[grupo_prod][1]))    #*fat_IPCA

    elif grupo_prod in ['CGC','DP-CGC']:
        return 15
    else:
        return 8.85*0.922381061   #este valor de aprox R$8.16 foi calculado com a arrecadacao do DP divulgado (R$99.2MM) dividido pelo TU declarado nas ODs (12.152MM ton (TU))

folder_matrizes = r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\Compartilhado\TEC\Tabelas\Resultados\EditaMatrizesV4-MEF_tarifasFTL-MediaTarifas-20260623\s2"
dfdist = pd.read_csv(r"D:\DATA\TTC Engenharia\ET - Equipe - General\BIDS_02_FerroviaTransNordestina\Compartilhado\TEC\Tabelas\Resultados\EditaMatrizesV4-MEF_tarifasFTL-MediaTarifas-20260623\matriz_distanciasFTL_shp.csv",sep=",")

arquivos = glob(folder_matrizes+'/*.txt',recursive=False)
arquivos.sort(key=os.path.basename) #ordena por data de alteracao (use "os.path.getmtime" para mais antigos primeiro)
tqdm_files=tqdm(arquivos)

#dataframe para tabela de resultado da FTL
df = pd.DataFrame({'PRODUTO':['GSA','GSM','OGSM','GL','CGC','CGNC','DP-GSA','DP-GSM','DP-OGSM','DP-GL','DP-CGC','DP-CGNC']})
df_tku = pd.DataFrame({'PRODUTO':['GSA','GSM','OGSM','GL','CGC','CGNC','DP-GSA','DP-GSM','DP-OGSM','DP-GL','DP-CGC','DP-CGNC']})
df_receita = pd.DataFrame({'PRODUTO':['GSA','GSM','OGSM','GL','CGC','CGNC','DP-GSA','DP-GSM','DP-OGSM','DP-GL','DP-CGC','DP-CGNC']})
#dataframe para tabela de resultado dos Portos
dfp = pd.DataFrame({'PRODUTO':['I-GSA','I-GSM','I-OGSM','I-GL','I-CGC','I-CGNC','E-GSA','E-GSM','E-OGSM','E-GL','E-CGC','E-CGNC']})

for arq in tqdm_files:
    arq_out = arq[:-4]+'a.csv'
    arq_out_pq = os.path.basename(arq)
    with open(arq,'r') as filein, open(arq_out,'w') as fileout:
        df[arq_out_pq] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
        df_tku[arq_out_pq] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
        df_receita[arq_out_pq] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
        dfp[arq_out_pq+"1"] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
        dfp[arq_out_pq+"2"] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
        dfp[arq_out_pq+"3"] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
        dfp[arq_out_pq+"4"] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
        dfp[arq_out_pq+"5"] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
        tqdm_lines=tqdm(filein)
        produtoatu=''
        fileout.write("PRODUCT,ORIGIN,DESTINATION,TONS_YEAR,DISTANCE,FARE_PER_TON,TOTAL_FARE\n")
        for line in tqdm_lines:
            vline=line.split(',')
            lineout=''
            if line[:1] != " ":
                lineout = ""

            # Identifica os produtos
            if line[:12] == "a matrix=mf1":
                lineout = ""
                produtoatu='GSA'
            elif line[:12] == "a matrix=mf2":
                lineout = ""
                produtoatu='GSM'
            elif line[:12] == "a matrix=mf3":
                lineout = ""
                produtoatu='OGSM'
            elif line[:12] == "a matrix=mf4":
                lineout = ""
                produtoatu='GL'
            elif line[:12] == "a matrix=mf5":
                lineout = ""
                produtoatu='CGC'
            elif line[:12] == "a matrix=mf6":
                lineout = ""
                produtoatu='CGNC'

            if line[:1] == " " and len(vline)==3:   #se for dados
                if int(vline[0])==350 and int(vline[1])==365:   #ajusta volume Pombinho
                    if produtoatu=="GSA":
                        lineout = produtoatu+",   350,   365, "+str(float(vline[2])*.55)
                    elif produtoatu=="GSM":
                        lineout = produtoatu+",    350,   365, "+str(float(vline[2])+800000)
                    elif produtoatu=="CGC":
                        lineout = produtoatu+",    350,   365, "+str(float(vline[2])*.55)
                    elif produtoatu in ['GL','OGSM','CGNC']:
                        lineout = produtoatu+",    350,   365, "+str(float(vline[2]))
                elif int(vline[0])==360 and int(vline[1])==355:   #ajusta volume Pombinho
                    if produtoatu=="GSA":
                        lineout = produtoatu+",    360,   355, "+str(float(vline[2])*.55)
                    elif produtoatu=="GSM":
                        lineout = produtoatu+",    360,   355, "+str(float(vline[2])+800000)
                    elif produtoatu=="CGC":
                        lineout = produtoatu+",    360,   355, "+str(float(vline[2])*.55)
                    elif produtoatu in ['GL','OGSM','CGNC']:
                        lineout = produtoatu+",    350,   365, "+str(float(vline[2]))
                elif int(int(vline[0])/10)==int(int(vline[1])/10):   #descarta entrada e saida pelo mesmo portao
                    lineout = ''
                elif int(vline[0])>=400 or int(vline[1])>=400:   #descarta volume pelo ramal da Carajas dentro de Itaqui
                    lineout = ''
                elif (vline[0][-1:] == "0" and vline[1][-1:] == "5"):   #descarta entrada pela saida e vice versa, ou duas entradas ou duas saidas
                    lineout = produtoatu+","+line

                if lineout != '':
                    vlineout=lineout.split(',')
                    #preenche tabela de resultados da FTL (TU,TKU e Receita)
                    produtoatu_proprio_ou_dp = produtoatu  #identifica se o produto eh proprio ou DP
                    if (int(vlineout[1])==350 and int(vlineout[2])==365) or (int(vlineout[1])==360 and int(vlineout[2])==355):
                        #produtoatu_proprio_ou_dp = "DP-"+produtoatu
                        #if produtoatu != "CGC":
                        produtoatu_proprio_ou_dp = "DP-"+produtoatu

                    #cria campos de distancia, tarifa por ton e total de receita
                    parODkm = dfdist.loc[(dfdist['ORIGEM'] == int(vlineout[1])) & (dfdist['DESTINO'] == int(vlineout[2])),'DISTANCIAS'].values[0] * corr_dist
                    if curva_frete == 'ANTT':
                        fare_per_ton = calcula_tarifa_ANTT(produtoatu_proprio_ou_dp,parODkm)
                    elif curva_frete == 'SAFF':
                        fare_per_ton = calcula_tarifa_SAFF(produtoatu_proprio_ou_dp,parODkm)
                    elif curva_frete == 'SAFF2':
                        fare_per_ton = calcula_tarifa_SAFF2(produtoatu_proprio_ou_dp,parODkm)
                    elif curva_frete == 'PNL':
                        fare_per_ton = calcula_tarifa_PNL(produtoatu_proprio_ou_dp,parODkm)
                    elif curva_frete == 'MEDIA':
                        fare_per_ton = calcula_tarifa_Media(produtoatu_proprio_ou_dp,parODkm)
                    total_fare = float(vlineout[3])*fare_per_ton
                    
                    if int(vlineout[1])<400 and int(vlineout[2])<400:  #nao computa volumes da exclusivamento da EFC em Itaqui
                        df.loc[df['PRODUTO'] == produtoatu_proprio_ou_dp, arq_out_pq] += float(vlineout[3])
                        df_tku.loc[df_tku['PRODUTO'] == produtoatu_proprio_ou_dp, arq_out_pq] += float(vlineout[3])*parODkm
                        df_receita.loc[df_receita['PRODUTO'] == produtoatu_proprio_ou_dp, arq_out_pq] += total_fare

                    #preenche tabela de resultados dos portos
                    #Itaqui FTL
                    if (int(vlineout[1])<350 and int(vlineout[2])==365):
                        dfp.loc[dfp['PRODUTO'] == "E-"+produtoatu, arq_out_pq+"1"] += float(vlineout[3])
                    if (int(vlineout[1])==360 and int(vlineout[2])<=349):
                        dfp.loc[dfp['PRODUTO'] == "I-"+produtoatu, arq_out_pq+"1"] += float(vlineout[3])
                    #Itaqui FTL-DP
                    if (int(vlineout[1])==350 and int(vlineout[2])==365):
                        dfp.loc[dfp['PRODUTO'] == "E-"+produtoatu, arq_out_pq+"2"] += float(vlineout[3])
                    if (int(vlineout[1])==360 and int(vlineout[2])==355):
                        dfp.loc[dfp['PRODUTO'] == "I-"+produtoatu, arq_out_pq+"2"] += float(vlineout[3])
                    #Itaqui EFC
                    if (int(vlineout[1])==410 and int(vlineout[2])==425):
                        dfp.loc[dfp['PRODUTO'] == "E-"+produtoatu, arq_out_pq+"3"] += float(vlineout[3])
                    if (int(vlineout[1])==420 and int(vlineout[2])==415):
                        dfp.loc[dfp['PRODUTO'] == "I-"+produtoatu, arq_out_pq+"3"] += float(vlineout[3])
                    #Pecem FTL
                    if int(vlineout[1])==50:
                        dfp.loc[dfp['PRODUTO'] == "I-"+produtoatu, arq_out_pq+"4"] += float(vlineout[3])
                    if int(vlineout[2])==55:
                        dfp.loc[dfp['PRODUTO'] == "E-"+produtoatu, arq_out_pq+"4"] += float(vlineout[3])
                    #Pecem Fortaleza (Mucuripe)
                    if int(vlineout[1])==10:
                        dfp.loc[dfp['PRODUTO'] == "I-"+produtoatu, arq_out_pq+"5"] += float(vlineout[3])
                    if int(vlineout[2])==15:
                        dfp.loc[dfp['PRODUTO'] == "E-"+produtoatu, arq_out_pq+"5"] += float(vlineout[3])

                    fileout.write(lineout.replace("\n","")+","+str(parODkm)+","+str(fare_per_ton)+","+str(total_fare)+"\n")

df.to_csv(folder_matrizes+"/ResumoFTL.csv",sep=",",index=False)
df_tku.to_csv(folder_matrizes+"/ResumoFTL-TKU.csv",sep=",",index=False)
df_receita.to_csv(folder_matrizes+"/ResumoFTL-Receita.csv",sep=",",index=False)
dfp.to_csv(folder_matrizes+"/ResumoPortos.csv",sep=",",index=False)
