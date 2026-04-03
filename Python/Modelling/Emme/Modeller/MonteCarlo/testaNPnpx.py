# -*- coding: utf-8 -*-
"""
Created on Fri Feb 26 17:14:11 2021

@author: egermani
"""

import numpy as np
import time
from os import walk

tempo = time.time()

comZ=False #True = npz (varias matrizes por arquivo), Falso = npy (uma matriz por arquivo)

if comZ:
    savePath = r"C:/Users/egerm/OneDrive - T.T.C. ENGENHARIA DE TRAFEGO E DE TRANSPORTES LTDA/Documentos/TTC/Projetos/Patr01/MonteCarlo/Captacao_Custos_Pessimista.npz"
    ee = np.load(savePath, allow_pickle=True)
    eee = ee['a'][()]
    #print(eee)
    for k in eee:
        print("saida: ", eee[k])

else:
    savePath = r"C:/Users/egerm/OneDrive - T.T.C. ENGENHARIA DE TRAFEGO E DE TRANSPORTES LTDA/Documentos/TTC/Projetos/Patr01/MonteCarlo/Mat_pessimista/"
    _, _, filenames = next(walk(savePath))
    for file in filenames:
        ee = np.load(savePath+file, allow_pickle=True)
        print("saida: ", file, ee)


print("%0.2f" % ((time.time()-tempo)), "segundos")
