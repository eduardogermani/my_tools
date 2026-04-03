import pandas as pd
from glob import glob

main_folder = 'd:/TTC/ProjetosAtivos/QFMP/Surveys/NovosBDparaGisPortal/TMC'

arquivos = arquivos = glob(main_folder+'/**/QFMP-TMC*.xlsx',recursive=True)

arqsai_main = main_folder+'/BD_TMC_TOTAL.xlsx'

df = pd.DataFrame()

for arq in arquivos:
    arqxls = pd.ExcelFile(arq)
    abas = arqxls.sheet_names  # see all sheet names
    print(arq)
    posto = arq.rstrip(".xlsx")
    for aba in abas:
        if aba=="DATA":
            db=arqxls.parse(aba)  # read a specific sheet to DataFrame
            db.insert(0,"SurveyPoint",posto)
            df = pd.concat([df, db], ignore_index=True)
            print("exportou xlsx")
df.to_excel(arqsai_main)
