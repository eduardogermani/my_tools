'''Script que le os arquivos csv da pasta que sao matrizes traversal da ferrovia no formato do Emme e elimina as linhas que a origem é uma saída e o destino é uma entrada.
    As entradas estão marcadas com final 0 e as saidas com final 5'''

from glob import glob 
from tqdm import tqdm
import os

def extraiPrduto(arq):
    b = arq.split('_')[1]
    if b.find('calib')>=0:
        b = b.replace('calib','')
        c = 'calib'
    elif b.find('cust')>=0:
        b = b.replace('cust','')
        c = 'cust'
    elif b.find('len')>=0:
        b = b.replace('len','')
        c = 'len'
    return b, c

folder_matrizes = r"D:\TTC\ProjetosAtivos\BIDS02\editaMatrizes\MatrizesCustos"

arquivos = glob(folder_matrizes+'/*.txt',recursive=False)
tqdm_files=tqdm(arquivos)
arq_out = folder_matrizes+'/BD.csv'

with open(arq_out,'w') as fileout:
    fileout.write('Arquivo;tipo;produto;chave;Origem;Destino;Valor\n')
    for arq in tqdm_files:
        nomearq = os.path.basename(arq)
        nomearq_produto, nomearq_calibOuCust = extraiPrduto(nomearq)
        with open(arq,'r') as filein:
            tqdm_lines=tqdm(filein)
            produtoatu=''
            for line in tqdm_lines:
                vline=line.split(';')
                lineout=''
                if line[:1] == " ":
                    lineout = nomearq+';'+nomearq_calibOuCust+';'+produtoatu+';'+vline[0].replace(' ','')+'-'+vline[1].replace(' ','')+';'+line.replace(' ','')

                # Identifica os produtos
                if line[:12] == "a matrix=mf1":
                    produtoatu='GSA'
                elif line[:12] == "a matrix=mf2":
                    produtoatu='GSM'
                elif line[:12] == "a matrix=mf3":
                    produtoatu='OGSM'
                elif line[:12] == "a matrix=mf4":
                    produtoatu='GL'
                elif line[:12] == "a matrix=mf5":
                    produtoatu='CGC'
                elif line[:12] == "a matrix=mf6":
                    produtoatu='CGNC'

                if produtoatu == nomearq_produto or nomearq_calibOuCust=="len":
                    fileout.write(lineout)


