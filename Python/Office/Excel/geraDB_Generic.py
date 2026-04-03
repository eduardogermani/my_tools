import pandas as pd
from glob import glob

main_folder = './'

arquivos = arquivos = glob(main_folder+'/**/*.xlsx',recursive=True)

arqsai_main = main_folder+'/arq_AXL_TOTAL.csv'

primeira=True

for arq in arquivos:
    arqxls = pd.ExcelFile(arq)
    abas = arqxls.sheet_names  # see all sheet names
    print(arq)
    posto = arq.rstrip(".xlsx")
    for aba in abas:
        if aba=="Data":
            print(aba)
            db=arqxls.parse(aba)  # read a specific sheet to DataFrame
            db.insert(0,"SurveyPoint",posto)
            print("inseriu posto")
            if primeira:
                db.to_csv(arqsai_main,index=None, header=True)
                primeira = False
            else:
                db.to_csv(arqsai_main,mode="a", index=None, header=False)

            print("exportou csv")

