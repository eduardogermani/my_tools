# -*- coding: utf-8 -*-
"""
Created on Fri Feb 26 14:24:09 2021

@author: egermani
"""

import pandas as pd
import numpy as np
import xlwings as xw


filePath = r"C:/Users/egerm/OneDrive - T.T.C. ENGENHARIA DE TRAFEGO E DE TRANSPORTES LTDA/Documentos/TTC/Projetos/Patr01/MonteCarlo/Captacao_Custos_Base.xlsx"
#filePath = r"C:/Users/egerm/OneDrive - T.T.C. ENGENHARIA DE TRAFEGO E DE TRANSPORTES LTDA/Documentos/TTC/Projetos/Patr01/MonteCarlo/Matrizes_Rezonaemento_PAOD.xlsx"
savePath = r"C:/Users/egerm/OneDrive - T.T.C. ENGENHARIA DE TRAFEGO E DE TRANSPORTES LTDA/Documentos/TTC/Projetos/Patr01/MonteCarlo/Mat_base/"

print("Abrindo arquivo Excel")
matatu = pd.read_excel(filePath, sheet_name=None, index_col=0)

#print(matatu)

print("Convertendo abas em matrizes")

for j in matatu:
    npm = matatu[j].to_numpy()
    np.save(savePath+j, npm)
    print(j)

#print(npa)
#print("Salvando arquivo npz")

#np.savez_compresed(savePath, a=npa)

'''
ee = np.load(savePath, allow_pickle=True)
eee = ee['a'][()]

for k in ee.files:
    print(k)

print("saida: ", eee['CGTI2020'])
'''

