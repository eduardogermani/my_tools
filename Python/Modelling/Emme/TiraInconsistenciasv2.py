'''Script que le os arquivos csv da pasta que sao matrizes traversal da ferrovia no formato do Emme e elimina as linhas que a origem é uma saída e o destino é uma entrada.
    As entradas estão marcadas com final 0 e as saidas com final 5'''

from glob import glob 
from tqdm import tqdm
import pandas as pd

folder_matrizes = r"D:\TTC\ProjetosAtivos\BIDS02\editaMatrizes\3oEnvio"

arquivos = arquivos = glob(folder_matrizes+'/*.txt',recursive=False)
tqdm_files=tqdm(arquivos)

df = pd.DataFrame({'PRODUTO':['GSA','GSM','OGSM','GL','CGC','CGNC','DP-GSA','DP-GSM','DP-OGSM','DP-GL','DP-CGC','DP-CGNC']})

for arq in tqdm_files:
    arq_out = arq[:-4]+'a.csv'
    with open(arq,'r') as filein,open(arq_out,'w') as fileout:
        df[arq_out] = [0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]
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
                elif int(int(vline[0])/10)==int(int(vline[1])/10):   #descarta entrada e saida pelo mesmo portao
                    lineout = ''
                elif (vline[0][-1:] == "0" and vline[1][-1:] == "5"):   #descarta entrada pela saida e vice versa, ou duas entradas ou duas saidas
                    lineout = line

                if lineout != '':
                    vlineout=lineout.split(',')
                    produtoatu_proprio_ou_dp = produtoatu
                    if (int(vlineout[0])>=350 and int(vlineout[1])==365) or (int(vlineout[0])==360 and int(vlineout[1])==355):
                        produtoatu_proprio_ou_dp = "DP-"+produtoatu
                    df.loc[df['PRODUTO'] == produtoatu_proprio_ou_dp, arq_out] += float(vlineout[2])

            fileout.write(lineout)

df.to_csv(folder_matrizes+"/Resumo.csv",sep=",",index=False)
