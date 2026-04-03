import pandas as pd

file_in=r"D:\TTC\ProjetosAtivos\QFMP\Surveys\TMC\arq_TMC_TOTAL_WKE.csv"
file_out=r"D:\TTC\ProjetosAtivos\QFMP\Surveys\TMC\arq_TMC_TOTAL_WKE1.csv"
pdf = pd.read_csv(file_in, dtype={"SurveyPoint":"string","Date":"string","Time":"string","SiteID":"string","ApproachID":"string","GroupID":"string","ClassID":"string","ClassDescription":"string","MovementID":"string","Count":"string"})

pdf=pdf.dropna(subset=['SurveyPoint','MovementID'])
#print(pdf["MovementID"].unique())
#pdf.describe(include = 'all')
pdf["Movementtype"] = pdf["MovementID"].apply(lambda col: col.split(".")[-1])
pdf["CountInt"] = pdf["Count"].fillna("0").apply(lambda x: "0" if x.strip() == '' else x).astype(float).astype(int)

pdf1=pdf.pivot(index=["SurveyPoint","Date","Time","SiteID","ApproachID","GroupID","ClassID","ClassDescription"],columns="Movementtype",values="CountInt")

pdf1.to_csv(file_out)
