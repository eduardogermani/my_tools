# -*- coding: utf-8 -*-
"""
Created on Mon Jan  4 22:26:28 2021

@author: egermani
"""
def warn(*args, **kwargs):
    pass
import warnings
warnings.warn = warn

import pandas as pd
import numpy as np
import time
from sklearn import preprocessing
from sklearn.preprocessing import FunctionTransformer
from sklearn.neural_network import MLPRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import explained_variance_score, mean_squared_error
from sklearn.ensemble import RandomForestRegressor





#selecione as combinacoes das variaveis (ajustar valor de comb_var manualmente)
# 1: Entrar com uma unica combinacao em uma lista
# 2: Entrar com diversas combinacoes pre-definidas em uma lista
# 3: A patir de uma combinacao, definir todas as cominacoes possiveis

#print("1. Cria combinações")

selected_cols=[]

combs =[['POP','RPC'],
        ['POP'],
        ['POPAB','PopCDE'],
        ['POP','CDE/AB'],
        ['POPB','PopCDE','RPC'],
        ['EMP','RPC'],
        ['EMP'],
        ['EMPT','EMPS','CDE/AB'],
        ['EMPT','EMPS','RPC'],
        ['EMPT'],
        ['EMP','CDE/AB'],
        ['POP','RFAM'],
        ['POPAB','CDE/AB'],
        ['PopCDE','CDE/AB'],
        ['POPA','POPB','POPC'],
        ['POPA','POPB'],
        ['POPAB','PopCDE','RFAM'],
        ['POPA','POPB','PopCDE'],
        ['MSUP','MCRE','M1GRAU'],
        ['MAT','CDE/AB'],
        ['MPUB','MPAR'],
        ['MPUB','MPAR','RPC'],
        ['M1GRAU','M2GRAU','MOUT'],
        ['MAT'],
        ['MSUP','M1GRAU','MCRE','MOUT'],
        ['MPUB','MPAR','CDE/AB'],
        ['MCRE','M1GRAU','M2GRAU'],
        ['M1GRAU','M2GRAU','CDE/AB'],
        ['M1GRAU','RPC'],
        ['MSUP','MCRE','CDE/AB'],
        ['p15a17','RPC','CDE/AB'],
        ['POPAB','CDE/AB'],
        ['POPC','RPC'],
        ['POPAB','PopCDE','RPC'],
        ['POPB'],
        ['POPB','POPDE'],
        ['POPC','RPC'],
        ['MOUT','MCRE','M2GRAU'],
        ['EMP','MOUT'],
        ['MPUB','EMPT'],
        ['MPAR'],
        ['EMP','M1GRAU'],
        ['EMPT','RPC'],
        ['POPA','RFAM','PopCDE'],
        ['POPDE','EMPS','RPC'],
        ['M1GRAU'],
        ['MCRE','RPC'],
        ['RPC'],
        ['EMP','M1GRAU'],
        ['POPB','MPAR'],
        ['POPAB'],
        ['M1GRAU','MOUT'],
        ['POPB','POPDE','MPAR'],
        ['EMPT'],
        ['MPUB','RPC'],
        ['EMPS','MSUP'],
        ['M1GRAU','CDE/AB'],
        ['EMPT','M1GRAU'],
        ['MSUP','EMPS'],
        ['MPUB','RPC']]

#print("Quatidade de combinacoes: ", len(combs), " (tempo decorrido: {})".format(time.time()-tempo))
#print("2. Loop de combinações")

#abre excel dos dados de entrada
dataset = pd.read_excel("DadosTabulados_PPM_MOT_POD2017.xlsx")


#cria vetor resultados                  
#mat_result = np.zeros((60,118))


# modelo
#model_name = "mlp_reg"
#model_name = "rfr"
models = ["mlp_reg","rfr"]


# Train test split? False=não, True=sim
tts = True

# Segmentacao de demanda a treinar
seg_dem = ['PBDT','PBDE','PBDO','PBND','ABDT','ABDE','ABDO','ABND']


for seg in seg_dem:
    for model_name in models:
        # guarda informações de horario de inicio
        tempo = time.time()
        named_tuple = time.localtime() # get struct_time
        time_string = time.strftime("%d/%m/%Y, %H:%M:%S", named_tuple)
        # abre arquido texto de saida
        arqsai = open("mat_result_{}-{}.txt".format(seg,model_name),"w")
        arqsai.write("Início: "+time_string+"\n")
        #result=""
       
        for comb in range(len(combs)):
            #print(comb, ','.join(combs[comb]))
            #cria vetor resultados                  
            v_result = [0]*127
            v_result[0]=','.join(combs[comb])
            #result = "\n"+','.join(combs[comb])+";"
            sel_cols = combs[comb]+['C11','PBDT']
            for cluster_n in [0,1,2,3,4,5,6,7,8,9,10,11,13]:
                for transf in range(3):  # 0 Puro, 1 Normalizado, 2 LN.
                    print("Combinação: Segmento: {}, model: {}, variaveis: {}, cluster: {}, transformada: {}".format(seg,model_name,comb,cluster_n,transf))
                    dataset_atu = dataset[sel_cols]
                    # filtra linhas do cluster
                    if cluster_n > 0:
                        dataset_atu = dataset_atu.query('C11=={}'.format(cluster_n))
                    # retira coluna C11 (clusters) dos dados
                    dataset_atu = dataset_atu.drop('C11', axis = 1)
                    #print(dataset_atu)
        
                    # Train/test split
                    X = dataset_atu.iloc[:,:-1].values
                    y = dataset_atu.iloc[:,-1].values
                    if tts:
                        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.10, random_state=42)
                    else:
                        X_train = X_test = X
                        y_train = y_test = y
        
                    #transforma variaveis (Norm, ln)
                    if transf == 1: #normaliza variaveis
                        X_train = preprocessing.normalize(X_train)
                        X_test = preprocessing.normalize(X_test)
                        #dataset_atu = preprocessing.normalize(dataset_atu, copy=False)
                    elif transf == 2: #ln das variaveis
                        transformer = FunctionTransformer(np.log1p)
                        X_train = transformer.transform(X_train)
                        X_test = transformer.transform(X_test)
                        y_train = transformer.transform(y_train.reshape(-1, 1))
                        y_test = transformer.transform(y_test.reshape(-1, 1))
                        #dataset_atu=dataset_atu.transform(lambda x: np.log(x))
                    #print(dataset_atu)
        
                    if model_name == "mlp_reg":
                        model = MLPRegressor(max_iter=5000,hidden_layer_sizes = (5,10,20, 30,10,5))
                    elif model_name == "rfr":
                        model = RandomForestRegressor(n_estimators=100, max_depth=3)
        
                    #treina o modelo
                    model.fit(X_train, y_train)
         
                    #extrai os resultados
                    y_hat = model.predict(X_test)
                    v_result[cluster_n*9+transf*3+1] = model.score(X_test, y_test)
                    v_result[cluster_n*9+transf*3+2] = explained_variance_score(y_test, y_hat)
                    v_result[cluster_n*9+transf*3+3] = mean_squared_error(y_test, y_hat, squared = False)
        
            result = ";".join(map(str, v_result))
            arqsai.write(result+"\n")
        
        named_tuple = time.localtime() # get struct_time
        time_string = time.strftime("%d/%m/%Y, %H:%M:%S", named_tuple)
        
        arqsai.write("Término: "+time_string+"\n")
        arqsai.close()
        #np.savetxt("mat_result.csv", mat_result, delimiter=";")
    























