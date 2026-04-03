'''Script que le os arquivos csv da pasta que sao matrizes traversal da ferrovia no formato do Emme e elimina as linhas que a origem é uma saída e o destino é uma entrada.
    As entradas estão marcadas com final 0 e as saidas com final 5'''

from glob import glob 
from tqdm import tqdm
import pandas as pd
import os
import warnings
from pandas.errors import PerformanceWarning

warnings.simplefilter(action='ignore', category=PerformanceWarning)

folder_matrizes = r"D:\TTC\ProjetosAtivos\BIDS02\editaMatrizes\4oEnvio"
dfdist = pd.read_csv(r"D:\TTC\ProjetosAtivos\BIDS02\editaMatrizes\4oEnvio\mat_distancias.csv",sep=",", index_col=0)
dfdist.columns = dfdist.columns.astype(int)

arquivos = glob(folder_matrizes+'/*.txt',recursive=False)
arquivos.sort(key=os.path.getmtime) #ordena por data de alteracao (mais antigos primeiro)
tqdm_files=tqdm(arquivos)

#dataframe para tabela de resultado da FTL
df = pd.DataFrame({'PRODUTO':['GSA','GSM','OGSM','GL','CGC','CGNC','DP-GSA','DP-GSM','DP-OGSM','DP-GL','DP-CGC','DP-CGNC']})
df_tku = pd.DataFrame({'PRODUTO':['GSA','GSM','OGSM','GL','CGC','CGNC','DP-GSA','DP-GSM','DP-OGSM','DP-GL','DP-CGC','DP-CGNC']})
#dataframe para tabela de resultado dos Portos
dfp = pd.DataFrame({'PRODUTO':['I-GSA','I-GSM','I-OGSM','I-GL','I-CGC','I-CGNC','E-GSA','E-GSM','E-OGSM','E-GL','E-CGC','E-CGNC']})


for arq in tqdm_files:
    arq_out = arq[:-4]+'a.csv'
    arq_out_pq = os.path.basename(arq)
    with open(arq,'r') as filein, open(arq_out,'w') as fileout:
        df[arq_out_pq] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
        df_tku[arq_out_pq] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
        dfp[arq_out_pq+"1"] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
        dfp[arq_out_pq+"2"] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
        dfp[arq_out_pq+"3"] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
        dfp[arq_out_pq+"4"] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
        dfp[arq_out_pq+"5"] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
        tqdm_lines=tqdm(filein)
        produtoatu=''
        for line in tqdm_lines:
            vline=line.split(',')
            lineout=''
            if line[:1] != " ":
                lineout = line

            # Identifica os produtos
            if line[:12] == "a matrix=mf1":
                lineout = "a matrix=mf1,'GSA'\n"
                produtoatu='GSA'
            elif line[:12] == "a matrix=mf2":
                lineout = "a matrix=mf1,'GSM'\n"
                produtoatu='GSM'
            elif line[:12] == "a matrix=mf3":
                lineout = "a matrix=mf1,'OGSM'\n"
                produtoatu='OGSM'
            elif line[:12] == "a matrix=mf4":
                lineout = "a matrix=mf1,'GL'\n"
                produtoatu='GL'
            elif line[:12] == "a matrix=mf5":
                lineout = "a matrix=mf1,'CGC'\n"
                produtoatu='CGC'
            elif line[:12] == "a matrix=mf6":
                lineout = "a matrix=mf1,'CGNC'\n"
                produtoatu='CGNC'

            if line[:1] == " " and len(vline)==3:   #se for dados
                if int(vline[0])==350 and int(vline[1])==365:   #ajusta volume Pombinho
                    if produtoatu=="GSA":
                        lineout = "    350,   365, "+str(float(vline[2])*.55)+"\n"
                    elif produtoatu=="GSM":
                        lineout = "    350,   365, "+str(float(vline[2])+800000)+"\n"
                    elif produtoatu=="CGC":
                        lineout = "    350,   365, "+str(float(vline[2])*.55)+"\n"
                    elif produtoatu in ['GL','OGSM','CGNC']:
                        lineout = "    350,   365, "+str(float(vline[2]))+"\n"
                elif int(vline[0])==360 and int(vline[1])==355:   #ajusta volume Pombinho
                    if produtoatu=="GSA":
                        lineout = "    360,   355, "+str(float(vline[2])*.55)+"\n"
                    elif produtoatu=="GSM":
                        lineout = "    360,   355, "+str(float(vline[2])+800000)+"\n"
                    elif produtoatu=="CGC":
                        lineout = "    360,   355, "+str(float(vline[2])*.55)+"\n"
                    elif produtoatu in ['GL','OGSM','CGNC']:
                        lineout = "    350,   365, "+str(float(vline[2]))+"\n"
                elif int(int(vline[0])/10)==int(int(vline[1])/10):   #descarta entrada e saida pelo mesmo portao
                    lineout = ''
                elif (vline[0][-1:] == "0" and vline[1][-1:] == "5"):   #descarta entrada pela saida e vice versa, ou duas entradas ou duas saidas
                    lineout = line

                if lineout != '':
                    vlineout=lineout.split(',')
                    #preenche tabela de resultados da FTL (TU)
                    produtoatu_proprio_ou_dp = produtoatu
                    if (int(vlineout[0])==350 and int(vlineout[1])==365) or (int(vlineout[0])==360 and int(vlineout[1])==355):
                        produtoatu_proprio_ou_dp = "DP-"+produtoatu
                    if int(vlineout[0])<400 and int(vlineout[1])<400:  #nao computa volumes da exclusivamento da EFC em Itaqui
                        df.loc[df['PRODUTO'] == produtoatu_proprio_ou_dp, arq_out_pq] += float(vlineout[2])
                        parODkm = dfdist.loc[int(vlineout[0]),int(vlineout[1])]
                        df_tku.loc[df_tku['PRODUTO'] == produtoatu_proprio_ou_dp, arq_out_pq] += float(vlineout[2])*parODkm

                    #preenche tabela de resultados dos portos
                    #Itaqui FTL
                    if (int(vlineout[0])<350 and int(vlineout[1])==365):
                        dfp.loc[dfp['PRODUTO'] == "E-"+produtoatu, arq_out_pq+"1"] += float(vlineout[2])
                    if (int(vlineout[0])==360 and int(vlineout[1])<=349):
                        dfp.loc[dfp['PRODUTO'] == "I-"+produtoatu, arq_out_pq+"1"] += float(vlineout[2])
                    #Itaqui FTL-DP
                    if (int(vlineout[0])==350 and int(vlineout[1])==365):
                        dfp.loc[dfp['PRODUTO'] == "E-"+produtoatu, arq_out_pq+"2"] += float(vlineout[2])
                    if (int(vlineout[0])==360 and int(vlineout[1])==355):
                        dfp.loc[dfp['PRODUTO'] == "I-"+produtoatu, arq_out_pq+"2"] += float(vlineout[2])
                    #Itaqui EFC
                    if (int(vlineout[0])==410 and int(vlineout[1])==425):
                        dfp.loc[dfp['PRODUTO'] == "E-"+produtoatu, arq_out_pq+"3"] += float(vlineout[2])
                    if (int(vlineout[0])==420 and int(vlineout[1])==415):
                        dfp.loc[dfp['PRODUTO'] == "I-"+produtoatu, arq_out_pq+"3"] += float(vlineout[2])
                    #Pecem FTL
                    if int(vlineout[0])==50:
                        dfp.loc[dfp['PRODUTO'] == "I-"+produtoatu, arq_out_pq+"4"] += float(vlineout[2])
                    if int(vlineout[1])==55:
                        dfp.loc[dfp['PRODUTO'] == "E-"+produtoatu, arq_out_pq+"4"] += float(vlineout[2])
                    #Pecem Fortaleza (Mucuripe)
                    if int(vlineout[0])==10:
                        dfp.loc[dfp['PRODUTO'] == "I-"+produtoatu, arq_out_pq+"5"] += float(vlineout[2])
                    if int(vlineout[1])==15:
                        dfp.loc[dfp['PRODUTO'] == "E-"+produtoatu, arq_out_pq+"5"] += float(vlineout[2])

            fileout.write(lineout)

df.to_csv(folder_matrizes+"/ResumoFTL.csv",sep=",",index=False)
df_tku.to_csv(folder_matrizes+"/ResumoFTL-TKU.csv",sep=",",index=False)
dfp.to_csv(folder_matrizes+"/ResumoPortos.csv",sep=",",index=False)
