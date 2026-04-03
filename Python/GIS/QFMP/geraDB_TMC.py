'''Roda: C:\Python\WPy64-3860\python-3.8.6.amd64\python geraDB_MCC.py'''

import pandas as pd
from glob import glob
from tqdm import tqdm

main_folder = r'D:\TTC\ProjetosAtivos\QFMP\Surveys\TMC'

arquivos = arquivos = glob(main_folder+'/**/*.xlsx',recursive=True)

filegroups = ("WKD", "WKE", "QLS")

for fg in filegroups:
    arqsai_main = main_folder+'/arq_TMC_TOTAL_'+fg+'.csv'
    tqdm_arq=tqdm(arquivos)
    primeira=True

    for arq in tqdm_arq:
        tqdm_arq.set_description(f'arq {arq}')

        if ("PTV" in arq) and ("RAW DATA" in arq) and (fg in arq):
            arqxls = pd.ExcelFile(arq)
            abas = arqxls.sheet_names  # see all sheet names
            #print(arq)
            #posto = arq.rstrip(".xlsx")
            posto = arq.split("\\")[-1].rstrip(".xlsx")
            for aba in abas:
                if aba=="DATA":
                    #print(aba)
                    db=arqxls.parse(aba)  # read a specific sheet to DataFrame
                    #print("leu aba Data")
                    #db.insert(0,"Sheet",aba)
                    #print("inseriu pasta")
                    db.insert(0,"SurveyPoint",posto)
                    #print("inseriu posto")
                    #arqsai = arq[:10]+"_"+aba+".csv"
                    #print(arqsai)
                    if primeira:
                        db.to_csv(arqsai_main,index=None, header=True)
                        primeira = False
                    else:
                        db.to_csv(arqsai_main,mode="a", index=None, header=False)
                    #print("exportou csv")

