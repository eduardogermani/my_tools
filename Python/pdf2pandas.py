import pandas as pd
import PyPDF2
#import numpy as np
#import tabula.io
#import camelot.io as camelot
from io import StringIO
from glob import glob
from tqdm import tqdm

folderpath = r"D:\DATA\TTC Engenharia\ET - Equipe - General\GEPR_01_ET_Lotes3e6PR\LEV_DADOS\Edital\2.2 Dados Tráfego Histórico\2.2.2 Historico Parana - Quebra por Hora\Caminhos do PR"
fileOut = r"D:\DATA\TTC Engenharia\ET - Equipe - General\GEPR_01_ET_Lotes3e6PR\LEV_DADOS\Edital\2.2 Dados Tráfego Histórico\2.2.2 Historico Parana - Quebra por Hora\Caminhos do PR\BancoDeDados.csv"
#filepath = r"D:\DATA\TTC Engenharia\ET - Equipe - General\GEPR_01_ET_Lotes3e6PR\LEV_DADOS\Edital\2.2 Dados Tráfego Histórico\2.2.2 Historico Parana - Quebra por Hora\Caminhos do PR\2019\2019-PRÇ-IMBITUVA-SENT-LESTE-AVI[1].pdf"

arquivos = arquivos = glob(folderpath+'/**/*.pdf',recursive=True)
tqdm_arq=tqdm(arquivos)

lineHeader = ("00:00","01:00","02:00","03:00","04:00","05:00","06:00","07:00","08:00","09:00","10:00","11:00","12:00","13:00","14:00","15:00","16:00","17:00","18:00","19:00","20:00","21:00","22:00","23:00")
df_final = pd.DataFrame()#columns=['Arquivo', 'Data', 'Hora','01','02','04','06','07','08','09','10','11','12','13','14','15','2A','4A','6A','Total'])

for arq in tqdm_arq:
    #print(arq)
    posto = arq.split("\\")[-1].rstrip(".pdf")
    tqdm_arq.set_description(f'arq {posto}')
    reader = PyPDF2.PdfReader(open(arq, mode='rb'))
    #posto = filepath.split("\\")[-1].rstrip(".pdf")
    primeira_do_arquivo=True
    for pg in range(len(reader.pages)):
        pgatu=reader.pages[pg]
        buf=StringIO(pgatu.extract_text())
        while linha := buf.readline():
            llinha =linha.replace("\n","").split(" ")
            if len(llinha)>1:
                if (llinha[-1] == "Total") and primeira_do_arquivo: #se e a linha de cabecalho das colunas
                    primeira_do_arquivo = False
                    colunas = ['Arquivo', 'Data', 'Hora']+llinha
                    df_arquivo = pd.DataFrame(columns=colunas)

                if llinha[1] in lineHeader:  #se e a linha de dados que tem a data
                    dataatu = llinha[0]
                    df_arquivo.loc[len(df_arquivo.index)] = [posto]+llinha
                if llinha[0] in lineHeader: #se e a linha de dados sem a data
                    df_arquivo.loc[len(df_arquivo.index)] = [posto,dataatu]+llinha
                    #print(linha)
    df_final = pd.concat([df_final, df_arquivo], ignore_index=True)

df_final.to_csv(fileOut)
