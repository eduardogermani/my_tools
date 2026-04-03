'''Roda: C:\Python\WPy64-3860\python-3.8.6.amd64\python geraDB_CC.py'''

#Script para agregar diversos arquivos de excel em um unico banco de dados

import pandas as pd
from glob import glob

main_folder = './'

arquivos = arquivos = glob(main_folder+'/**/*.xlsx',recursive=True)

arqsai_main = main_folder+"arq_Main.csv"
arqsai_PickUps = main_folder+"arq_PickUps.csv"
arqsai_Deliveries = main_folder+"arq_Deliveries.csv"

# inicializa arquivos de saida
'''with open(arqsai_main,"w") as f:
    f.write("SurveyPonit,Sheet,RecordID,Initials,DateTime,Duration,Latitude,Longitude,Location_ID,Plate,Vehicle_Type,Q1_1,Q1_2,Q1_a,Q1_b,Q1_c,Q2_d,Q3_1,Q3_2,Q3_a,Q3_b,Q4,Q5_1,Q5_2,Q6,Q7,Q8,Q9a,Q9b,Q10a_1,Q10a_2,Q10b_1,Q10b_2,Q11a_1,Q11a_2,Q11b_1,Q11b_2,Q12,Q13,Q14,Q15,Q16"+"\n")
with open(arqsai_pickups,"w") as f:
    f.write("SurveyPonit,Sheet,RecordID,Sequence,Latitude,Longitude,Purpose,Description,Last_Stop"+"\n")
with open(arqsai_deliveries,"w") as f:
    f.write("SurveyPonit,Sheet,RecordID,Sequence,Latitude,Longitude,Purpose,Description,Last_Stop"+"\n")'''

primeiraMain=True
primeiraPickUps=True
primeiraDeliveries=True

for arq in arquivos:
    arqxls = pd.ExcelFile(arq)
    abas = arqxls.sheet_names  # see all sheet names
    print(arq)
    posto = arq.rstrip(".xlsx")
    for aba in abas:
        print(aba)
        db=arqxls.parse(aba)  # read a specific sheet to DataFrame
        print("leu aba Main")
        db.insert(0,"Sheet",aba)
        print("inseriu pasta")
        db.insert(0,"SurveyPoint",posto)
        print("inseriu posto")
        #arqsai = arq[:10]+"_"+aba+".csv"
        #print(arqsai)
        if aba=="Main" :
            #db.to_csv(arqsai_main,mode="a", index=None, header=False)
            if primeiraMain:
                db.to_csv(arqsai_main,index=None, header=True)
                primeiraMain = False
            else:
                db.to_csv(arqsai_main,mode="a", index=None, header=False)

        elif aba=="PickUps" :
            #db.to_csv(arqsai_pickups,mode="a", index=None, header=False)
            if primeiraPickUps:
                db.to_csv(arqsai_PickUps,index=None, header=True)
                primeiraPickUps = False
            else:
                db.to_csv(arqsai_PickUps,mode="a", index=None, header=False)

        elif aba=="Deliveries" :
            #db.to_csv(arqsai_deliveries,mode="a", index=None, header=False)
            if primeiraDeliveries:
                db.to_csv(arqsai_Deliveries,index=None, header=True)
                primeiraDeliveries = False
            else:
                db.to_csv(arqsai_Deliveries,mode="a", index=None, header=False)

        print("exportou csv")

