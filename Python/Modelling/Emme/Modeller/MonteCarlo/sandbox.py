# -*- coding: utf-8 -*-
"""
Created on Sat Feb 13 10:09:01 2021

@author: egermani
"""

import pandas as pd
import numpy as np
import xlwings as xw


#print(xw.__path__)
#Open the VBA editor withAlt-F11•  Then go toFile > Import File...and import thexlwings.basfile. It can be found in thedirectory of yourxlwingsinstallation

filePath = r"C:\Users\egerm\OneDrive - T.T.C. ENGENHARIA DE TRAFEGO E DE TRANSPORTES LTDA\Documentos\TTC\Projetos\Patr01\MonteCarlo\dados.xlsm"

wb = xw.Book(filePath)
sheet = wb.sheets['POP']

#dfx = pd.concat([df for df in analysisdict.values()], ignore_index=True)
anos={2020:0,2021:1,2022:2,2023:3,2024:4,2025:5,2030:6,2035:7,2040:8,2045:9,2050:10}
ano = 2020

variaveis=[ "POP",
            "POPA",
            "POPB",
            "POPC",
            "POPAB",
            "POPDE",
            "POPCDE",
            "P15A17",
            "RFAM",
            "RPC",
            "EMP",
            "EMPS",
            "EMPT",
            "MAT",
            "MPAR",
            "MPUB",
            "MCRE",
            "M1GRAU",
            "M2GRAU",
            "MSUP",
            "MOUT",
            "Z132",
            "Z504"]
dicDF = {}
for var in variaveis:
    dicDF[var]=wb.sheets[var].range('A1').options(pd.DataFrame, 
                             header=1,
                             index=False, 
                             expand='table').value

#print(dicDF)
#print(dicDF["POP"].loc[:,anoatu])


dicNP = {}
for var in variaveis:
    dicNP[var]=wb.sheets[var].range('B1').options(np.array,expand='table').value

#print(dicNP["POP"])

clPBDT={1:[242,243,244,245,246,247,249,252,253,285,417,418,419,420,421,422,423,424,425,426,427,428,429,430,431,432,433,434,435,436,437,438,439,440,441,442,443,444,445,446,447,448,449,450,451,452,453,454,455,456,457,458,459],
    2:[386,387,388,389,390,391,394,395,398,399,400,401,402,403,404,405,406,407,408,409,410,411,412,413,414,415,416],
    31:[46,47,48,170,171,172,173,177,181,182,186,190,197,198,209,213,214,215,216,217,220,221,222,223,225,228,231,232,234,255,256,265,266,267,397],
    32:[174,175,176,180,183,184,185,187,188,189,192,193,194,195,196,199,200,201,202,203,204,206,207,211,212,218,219,226,230,233,235,257,258,259,260,261,262,263,264],
    4:[110,115,121,122,123,124,125,126,127,133,134,135,136,137,138,139,140,141,142,145,147,148,151,152,153,154,155,156,157,158,159,160,162,163],
    51:[3,4,5,6,7,18,19,20,21,22,25,26,27,28,29,30,31,35,36,41,43,44,45,56,57,58,61,64,65,68,71,74,75,77,78,80,83,84,90,100,107,166,168,169,208,210,238,240,250,251,254,269,274,275,300],
    52:[1,2,8,9,10,11,12,13,14,15,16,17,23,24,32,33,34,37,38,39,40,42,49,52,53,54,55,63,66,67,69,70,72,73,79,82,85,86,87,91,92,93,94,98,99,106,108,128,129,130,131,164,165,167,236,237,239,241,270,302,303,340],
    6:[272,273,276,277,279,280,281,282,283,284,286,287,288,289,290,291,292,293,294,295,304,306,307,308,309,310,311,312,313,314,315,320,323,324,325,326,460,461,462,463,464],
    7:[117,118,119,150,343,344,345,347,348,350,351,355,356,357,358,359,360,361,517],
    8:[111,112,113,316,318,319,321,322,327,328,329,330,331,332,333,334,335,336,337,338,342,476,477,480,481,482,483,484,485,486,487,488,489,490,491,492,493,494,495,496,497,498,499,500,501,502,503,504,505,514],
    9:[50,51,60,62,76,81,89,95,96,97,101,102,103,104,105,268,301,317,341],
    10:[296,297,299,466,467,469,470,471,472,473,474,475,506,507,509,511,512,513],
    11:[161,362,363,364,365,366,367,368,369,370,371,372,373,375,376,378,379,380,382,383,384],
    13:[59,88,109,116,144,205,227,229,278,298,305,377,393,396,465,468,508,515,516]}


eqPBDT={
    1:"np.exp(1.066622*np.log({POP})+0.5061056*np.log({RPC})-5.935046)".format(POP = 'dicNP["POP"][clPBDT[cluster],anos[ano]]', RPC = 'dicNP["RPC"][clPBDT[cluster],anos[ano]]')}
#1:"exp(1.066622*ln("+POP[anoescolhido]+")+0.5061056*ln("+RPC[anoescolhido]+")-5.935046)"}


resul = np.zeros(518)
#temp = dicNP["POP"][clPBDT[1],anos[ano]]
#resul[clPBDT[1]]=temp

print(eqPBDT[1])
#print(eval(eqPBDT[1]))

for cluster in clPBDT:
    resul[clPBDT[cluster]]=eval(eqPBDT[1])
#    resul[clPBDT[cluster]]=dicNP["POP"][clPBDT[cluster],anos[ano]]
    


#resul[clPBDT[1]]=dicNP["POP"][clPBDT[1],anos[ano]]
print(resul)

linhas=np.array([0,1,2])

#resul[dicNP["POP"][clPBDT[1]]] = dicNP["POP"][clPBDT[1],1]
#print (dicNP["POP"][linhas,1])

#resul[dicNP["POP"][linhas]] = dicNP["POP"][linhas,1]

#print(resul)




















#sheets = xw.sheets
#print(sheets)
#print(sheets[0])



'''
df = sheet.range('A1').options(pd.DataFrame, 
                             header=1,
                             index=False, 
                             expand='table').value

print(df)
'''