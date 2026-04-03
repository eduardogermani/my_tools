# -*- coding: utf-8 -*-
"""
Created on Fri Jan  1 22:08:18 2021

@author: egermani
"""

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor

filepath = "DadosTabulados_PPM_MOT_POD2017.xlsx"
dataset = pd.read_excel(filepath)
#print(dataset['ZONA'])

x = np.array(dataset['POP']).reshape(-1,1)
y = np.array(dataset['PBDT'])
#model = LinearRegression()

model=LinearRegression().fit(x, y)
r_sq = model.score(x, y)
print("Regressao Linear")
print('coefficient of determination:', r_sq)
print('intercept:', model.intercept_)
print('slope:', model.coef_)



model = RandomForestRegressor(n_estimators=100, max_depth=3).fit(x, y)
r_sq = model.score(x, y)
print("\nRandom Forrest Regressor")
print('coefficient of determination:', r_sq)

