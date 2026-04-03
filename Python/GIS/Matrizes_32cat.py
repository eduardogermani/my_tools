import pandas as pd
import numpy as np
from tqdm import tqdm
import os

arqentTele_path = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\OD Telefonia\RECEBIDO\20231116_mar2023-SS\20231116_mar2023\matriz\odmatrix.csv"
arqentOD_path = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Tabelas\PesquisasOD\OD-AutoCam32.csv"
arqsai_novodb = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Tabelas\PesquisasOD\Tele_e_OD32.csv"
arqsai_matrizes1 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Tabelas\PesquisasOD\MatrizesTele_e_OD_AUTOS32a.csv"
arqsai_matrizes2 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Tabelas\PesquisasOD\MatrizesTele_e_OD_CAM32.csv"
pd.options.display.max_columns = None
pd.options.display.float_format = '{:.15f}'.format

df_Tele = pd.read_csv(arqentTele_path, delimiter="|")
df_OD = pd.read_csv(arqentOD_path, delimiter=";")

filter_col = [col for col in df_Tele if col.startswith('SL_')]
df_Tele['Num_atrav']=df_Tele[filter_col].ne(0).sum(axis=1)
df_Tele['viag_1posto'] = df_Tele.vei_viagens / df_Tele.Num_atrav

#postos da telefonia que nao tem OD, pega o(s) posto(s) mais similar(es)
dpostos_similares = {'P109':['P108'],'P112':['P111','P113'],'P151':['P101B'],'P152':['P102B'],'P153':['P102B'],'P154':['P104','P102B','P105'],'P155':['P105','P104','P102B'],'P156':['P105'],'P157':['P104'],'P158':['P104'],'P159':['P104','P103'],'P160':['P103','P03'],'P161':['P106'],'P162':['P111','P110'],'P163':['P111','P113'],'P202':['P201'],'P204':['P103','P03'],'P205':['P103','P03'],'P206':['P103','P03'],'P207':['P203'],'P208':['P203'],'P209':['P203'],'P251':['P201'],'P252':['P201'],'P253':['P203'],'P254':['P104','P103','P101B'],'P255':['P103','P104','P101B'],'P256':['P103','P104','P101B'],'P257':['P103','P104','P101B'],'P351':['P301','P302'],'P352':['P303','P304'],'P353':['P304'],'P451':['P502','P402'],'P452':['P502','P402'],'P453':['P402','P402'],'P454':['P402','P407'],'P455':['P407'],'P456':['P405','P406','P407'],'P457':['P401','P403','P405','P404'],'P458':['P401'],'P505':['P513','P507'],'P512':['P511'],'P551':['P513','P507'],'P552':['P507'],'P553':['P506'],'P554':['P508'],'P555':['P508'],'P556':['P506'],'P557':['P506'],'P558':['P509','P506'],'P559':['P509','P506'],'P560':['P509'],'P562':['P509','P511'],'P563':['P511'],'P564':['P508','P510'],'P565':['P504','P501'],'P566':['P503','P501','P502'],'P567':['P502','P501'],'P568':['P501'],'P569':['P507'],'P570':['P507'],'P571':['P511']}

categorias = ('1-BAIXA_RENDA:M0','2-BAIXA_RENDA:M1','3-BAIXA_RENDA:M2','4-BAIXA_RENDA:A0','5-BAIXA_RENDA:A1','6-BAIXA_RENDA:A2','7-MEDIA_RENDA:M0','8-MEDIA_RENDA:M1','9-MEDIA_RENDA:M2','10-MEDIA_RENDA:A0','11-MEDIA_RENDA:A1','12-MEDIA_RENDA:A2','13-ALTA_RENDA:M0','14-ALTA_RENDA:M1','15-ALTA_RENDA:M2','16-ALTA_RENDA:A0','17-ALTA_RENDA:A1','18-ALTA_RENDA:A2','19-BAIXA_FREQ:M0','20-BAIXA_FREQ:A0','21-2_3e_NR:M','22-2_3e_NR:A','23-2_3e_R:M','24-2_3e_R:A','25-4_5e_NR:M','26-4_5e_NR:A','27-4_5e_R:M','28-4_5e_R:A','29-6+e_NR:M','30-6+e_NR:A','31-6+e_R:M','32-6+e_R:A')
classesEmme = ('c1','c2','c3','c4','c5','c6','c7','c8','c9','c10','c11','c12','c13','c14','c15','c16','c17','c18','c19','c20','c21','c22','c23','c24','c25','c26','c27','c28','c29','c30','c31','c32')

lista_postos_tele = [posto.removeprefix('SL_') for posto in filter_col]
lista_postos_OD = pd.unique(df_OD["POSTO"]).tolist()
lista_postos_tot = list(set(lista_postos_tele+lista_postos_OD))
lista_negra = []
#lista_negra = ['P101B','P102B','P105','P113','P401','P402','P403','P404','P405','P406','P407','P501','P502','P513']

lista_postos_tot = [x for x in lista_postos_tot if x not in lista_negra] #retira do processamento os postos da lista negra

#lista_postos_tot = ['P109']

tqdm_lista_postos_tot=tqdm(lista_postos_tot)

df_novoTele = pd.DataFrame(columns=['origem','destino','veiculo_tipo','vei_viagens','Num_atrav','viag_1posto','posto','c1','c2','c3','c4','c5','c6','c7','c8','c9','c10','c11','c12','c13','c14','c15','c16','c17','c18','c19','c20','c21','c22','c23','c24','c25','c26','c27','c28','c29','c30','c31','c32'])
for postoatu in tqdm_lista_postos_tot:
    tqdm_lista_postos_tot.set_description(f'trip {postoatu}')

    columnatu = "SL_"+postoatu
    #postoatu = col.removeprefix('SL_')
    if (postoatu in lista_postos_tele) and (postoatu in lista_postos_OD): # se tem o posto nas duas bases:
        #pega proporcao das categorias desse posto da OD, mantem o total da od de telefonia e acrescenta os registros da OD convencional
        #Autos
        df_TelePostoatu = df_Tele.loc[(df_Tele["veiculo_tipo"]=="passageiros")&(df_Tele[columnatu]>0)].copy()
        numregTele = df_TelePostoatu['viag_1posto'].count()
        numviagTele = df_TelePostoatu['viag_1posto'].sum()

        df_ODPostoatu = df_OD.loc[(df_OD["AutoCam"]=="A")&(df_OD["POSTO"]==postoatu)].copy()
        numregOD = df_ODPostoatu['FAT_EXP_DIA_SEM_DUPCTG'].count()
        numviagOD = df_ODPostoatu['FAT_EXP_DIA_SEM_DUPCTG'].sum()

        #Calcula fatores de ajuste do fator de expansao
        fat_aj_tele = numregTele / (numregTele+numregOD)
        fat_aj_OD = numviagTele*(1-fat_aj_tele) / numviagOD

        #Calcula proporcoes por categoria da OD para ser aplicado na telefonia
        df_ptTot1 = pd.pivot_table(df_ODPostoatu, values="FAT_EXP_DIA_SEM_DUPCTG", index=['AutoCam'], aggfunc="sum") #totais de viagem de autos e caminhoes
        df_ptTotCat1 = pd.pivot_table(df_ODPostoatu, values="FAT_EXP_DIA_SEM_DUPCTG", index=['AutoCam','CATEGORIA_32'], aggfunc="sum") #totais de viagem por categoria
        merged_df = df_ptTotCat1.merge(df_ptTot1[['FAT_EXP_DIA_SEM_DUPCTG']], left_on='AutoCam', right_index=True)
        df_ptTotCat1['prop'] = merged_df['FAT_EXP_DIA_SEM_DUPCTG_x'] / merged_df['FAT_EXP_DIA_SEM_DUPCTG_y']

        #prepara e insere registros da telefonia no novo banco
        df_TelePostoatu["posto"] = postoatu

        for j in range(32):
            if j<20:
                try:
                    df_TelePostoatu[classesEmme[j]] =  df_ptTotCat1.loc[("A",categorias[j])]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
                except:
                    df_TelePostoatu[classesEmme[j]] = 0
            else:
                df_TelePostoatu[classesEmme[j]] = 0
        '''
        df_TelePostoatu["c1"] =  df_ptTotCat1.loc[("A","1-BAIXA_RENDA")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c2"] =  df_ptTotCat1.loc[("A","2-MEDIA_RENDA")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c3"] =  df_ptTotCat1.loc[("A","3-ALTA_RENDA")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c4"] =  df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c5"] =  df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c6"] =  df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c7"] =  df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c8"] =  df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c9"] =  df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c10"] = df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c11"] = df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c12"] = df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c13"] = df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c14"] = df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c15"] = df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c16"] = df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c17"] = df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c18"] = df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c19"] = df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c20"] = df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c21"] = 0
        df_TelePostoatu["c22"] = 0
        df_TelePostoatu["c23"] = 0
        df_TelePostoatu["c24"] = 0
        df_TelePostoatu["c25"] = 0
        df_TelePostoatu["c26"] = 0
        df_TelePostoatu["c27"] = 0
        df_TelePostoatu["c28"] = 0
        df_TelePostoatu["c29"] = 0
        df_TelePostoatu["c30"] = 0
        df_TelePostoatu["c31"] = 0
        df_TelePostoatu["c32"] = 0'''
        #copia Telefonia para novo banco
        df_novoTele = pd.concat([df_novoTele, df_TelePostoatu], ignore_index=True, join='inner')

        #prepara e insere registros da OD no novo banco
        df_ODPostoatu=df_ODPostoatu.rename(columns={'ZONA_ORIG':'origem','ZONA_DEST':'destino','CATEGORIA_32':'veiculo_tipo','FAT_EXP_DIA_SEM_DUPCTG':'viag_1posto','POSTO':'posto' })
        for j in range(32):
            if j<20:
                try:
                    df_ODPostoatu[classesEmme[j]] =  df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']==categorias[j],"viag_1posto"]*fat_aj_OD
                except:
                    df_ODPostoatu[classesEmme[j]] = 0
            else:
                df_ODPostoatu[classesEmme[j]] = 0

        '''df_ODPostoatu["c1"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="1-BAIXA_RENDA","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c2"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="2-MEDIA_RENDA","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c3"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="3-ALTA_RENDA","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c4"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="4-BAIXA_FREQ","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c5"] = 0
        df_ODPostoatu["c6"] = 0
        df_ODPostoatu["c7"] = 0
        df_ODPostoatu["c8"] = 0
        df_ODPostoatu["c9"] = 0
        df_ODPostoatu["c10"] = 0'''

        df_novoTele = pd.concat([df_novoTele, df_ODPostoatu], ignore_index=True, join='inner')

        #print(df_novoTele.tail(10))
    
        #Cam
        df_TelePostoatu = df_Tele.loc[(df_Tele["veiculo_tipo"]=="frete")&(df_Tele[columnatu]>0)].copy()
        numregTele = df_TelePostoatu['viag_1posto'].count()
        numviagTele = df_TelePostoatu['viag_1posto'].sum()

        df_ODPostoatu = df_OD.loc[(df_OD["AutoCam"]=="C")&(df_OD["POSTO"]==postoatu)].copy()
        numregOD = df_ODPostoatu['FAT_EXP_DIA_SEM_DUPCTG'].count()
        numviagOD = df_ODPostoatu['FAT_EXP_DIA_SEM_DUPCTG'].sum()

        #Calcula fatores de ajuste do fator de expansao
        fat_aj_tele = numregTele / (numregTele+numregOD)
        fat_aj_OD = numviagTele*(1-fat_aj_tele) / numviagOD

        #Calcula proporcoes por categoria da OD para ser aplicano na telefonia
        df_ptTot1 = pd.pivot_table(df_ODPostoatu, values="FAT_EXP_DIA_SEM_DUPCTG", index=['AutoCam'], aggfunc="sum") #totais de viagem de autos e caminhoes
        df_ptTotCat1 = pd.pivot_table(df_ODPostoatu, values="FAT_EXP_DIA_SEM_DUPCTG", index=['AutoCam','CATEGORIA_32'], aggfunc="sum") #totais de viagem por categoria
        merged_df = df_ptTotCat1.merge(df_ptTot1[['FAT_EXP_DIA_SEM_DUPCTG']], left_on='AutoCam', right_index=True)
        df_ptTotCat1['prop'] = merged_df['FAT_EXP_DIA_SEM_DUPCTG_x'] / merged_df['FAT_EXP_DIA_SEM_DUPCTG_y']

        #prepara e insere registros da telefonia no novo banco
        df_TelePostoatu["posto"] = postoatu
        for j in range(32):
            if j<20:
                df_TelePostoatu[classesEmme[j]] = 0
            else:
                try:
                    df_TelePostoatu[classesEmme[j]] = df_ptTotCat1.loc[("C",categorias[j])]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
                except:
                    df_TelePostoatu[classesEmme[j]] = 0

        '''
        df_TelePostoatu["c1"] = 0
        df_TelePostoatu["c2"] = 0
        df_TelePostoatu["c3"] = 0
        df_TelePostoatu["c4"] = 0
        df_TelePostoatu["c5"] = df_ptTotCat1.loc[("C","5-2_3e_NR")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c6"] = df_ptTotCat1.loc[("C","6-2_3e_R")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c7"] = df_ptTotCat1.loc[("C","7-4_5e_NR")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c8"] = df_ptTotCat1.loc[("C","8-4_5e_R")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c9"] = df_ptTotCat1.loc[("C","9-6+e_NR")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c10"] = df_ptTotCat1.loc[("C","10-6+e_R")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele'''
        #copia Telefonia para novo banco
        df_novoTele = pd.concat([df_novoTele, df_TelePostoatu], ignore_index=True, join='inner')

        #prepara e insere registros da OD no novo banco
        df_ODPostoatu=df_ODPostoatu.rename(columns={'ZONA_ORIG':'origem','ZONA_DEST':'destino','CATEGORIA_32':'veiculo_tipo','FAT_EXP_DIA_SEM_DUPCTG':'viag_1posto','POSTO':'posto' })

        for j in range(32):
            if j<20:
                df_ODPostoatu[classesEmme[j]] = 0
            else:
                try:
                    df_ODPostoatu[classesEmme[j]] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']==categorias[j],"viag_1posto"]*fat_aj_OD
                except:
                    df_ODPostoatu[classesEmme[j]] = 0

        '''
        df_ODPostoatu["c1"] = 0
        df_ODPostoatu["c2"] = 0
        df_ODPostoatu["c3"] = 0
        df_ODPostoatu["c4"] = 0
        df_ODPostoatu["c5"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="5-2_3e_NR","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c6"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="6-2_3e_R","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c7"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="7-4_5e_NR","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c8"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="8-4_5e_R","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c9"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="9-6+e_NR","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c10"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="10-6+e_R","viag_1posto"]*fat_aj_OD'''

        df_novoTele = pd.concat([df_novoTele, df_ODPostoatu], ignore_index=True, join='inner')

    elif (postoatu in lista_postos_tele) and (postoatu not in lista_postos_OD): # se tem o posto so na telefonia:
        #pega proporcao das categorias globais da OD
        #Autos
        df_TelePostoatu = df_Tele.loc[(df_Tele["veiculo_tipo"]=="passageiros")&(df_Tele[columnatu]>0)].copy()

        if True: #usa proporcoes de postos similares (True) ou globais (False)
            df_ODPostoatu = df_OD.loc[(df_OD["AutoCam"]=="A")&(df_OD["POSTO"].isin(dpostos_similares[postoatu]))].copy()
        else:
            df_ODPostoatu = df_OD

        #prepara proporcoes globais da OD
        df_ptTot1 = pd.pivot_table(df_ODPostoatu, values="FAT_EXP_DIA_SEM_DUPCTG", index=['AutoCam'], aggfunc="sum")
        df_ptTotCat1 = pd.pivot_table(df_ODPostoatu, values="FAT_EXP_DIA_SEM_DUPCTG", index=['AutoCam','CATEGORIA_32'], aggfunc="sum")
        merged_df = df_ptTotCat1.merge(df_ptTot1[['FAT_EXP_DIA_SEM_DUPCTG']], left_on='AutoCam', right_index=True)
        df_ptTotCat1['prop'] = merged_df['FAT_EXP_DIA_SEM_DUPCTG_x'] / merged_df['FAT_EXP_DIA_SEM_DUPCTG_y']

        #prepara e insere registros da telefonia no novo banco
        df_TelePostoatu["posto"] = postoatu
        for j in range(32):
            if j<20:
                try:
                    df_TelePostoatu[classesEmme[j]] =  df_ptTotCat1.loc[("A",categorias[j])]["prop"]*df_TelePostoatu["viag_1posto"]
                except:
                    df_TelePostoatu[classesEmme[j]] =  0
            else:
                df_TelePostoatu[classesEmme[j]] = 0

        '''df_TelePostoatu["c1"] = df_ptTotCat1.loc[("A","1-BAIXA_RENDA")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c2"] = df_ptTotCat1.loc[("A","2-MEDIA_RENDA")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c3"] = df_ptTotCat1.loc[("A","3-ALTA_RENDA")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c4"] = df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c5"] = 0
        df_TelePostoatu["c6"] = 0
        df_TelePostoatu["c7"] = 0
        df_TelePostoatu["c8"] = 0
        df_TelePostoatu["c9"] = 0
        df_TelePostoatu["c10"] = 0'''
        #copia Telefonia para novo banco
        df_novoTele = pd.concat([df_novoTele, df_TelePostoatu], ignore_index=True, join='inner')

        #Cam
        df_TelePostoatu = df_Tele.loc[(df_Tele["veiculo_tipo"]=="frete")&(df_Tele[columnatu]>0)].copy()

        if True: #usa proporcoes de postos similares (True) ou globais (False)
            df_ODPostoatu = df_OD.loc[(df_OD["AutoCam"]=="C")&(df_OD["POSTO"].isin(dpostos_similares[postoatu]))].copy()
        else:
            df_ODPostoatu = df_OD

        #Calcula proporcoes por categoria da OD para ser aplicano na telefonia
        df_ptTot1 = pd.pivot_table(df_ODPostoatu, values="FAT_EXP_DIA_SEM_DUPCTG", index=['AutoCam'], aggfunc="sum") #totais de viagem de autos e caminhoes
        df_ptTotCat1 = pd.pivot_table(df_ODPostoatu, values="FAT_EXP_DIA_SEM_DUPCTG", index=['AutoCam','CATEGORIA_32'], aggfunc="sum") #totais de viagem por categoria
        merged_df = df_ptTotCat1.merge(df_ptTot1[['FAT_EXP_DIA_SEM_DUPCTG']], left_on='AutoCam', right_index=True)
        df_ptTotCat1['prop'] = merged_df['FAT_EXP_DIA_SEM_DUPCTG_x'] / merged_df['FAT_EXP_DIA_SEM_DUPCTG_y']

        #prepara e insere registros da telefonia no novo banco
        df_TelePostoatu["posto"] = postoatu
        for j in range(32):
            if j<20:
                df_TelePostoatu[classesEmme[j]] = 0
            else:
                try:
                    df_TelePostoatu[classesEmme[j]] = df_ptTotCat1.loc[("C",categorias[j])]["prop"]*df_TelePostoatu["viag_1posto"]
                except:
                    df_TelePostoatu[classesEmme[j]] = 0

        '''df_TelePostoatu["c1"] = 0
        df_TelePostoatu["c2"] = 0
        df_TelePostoatu["c3"] = 0
        df_TelePostoatu["c4"] = 0
        df_TelePostoatu["c5"] = df_ptTotCat1.loc[("C","5-2_3e_NR")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c6"] = df_ptTotCat1.loc[("C","6-2_3e_R")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c7"] = df_ptTotCat1.loc[("C","7-4_5e_NR")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c8"] = df_ptTotCat1.loc[("C","8-4_5e_R")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c9"] = df_ptTotCat1.loc[("C","9-6+e_NR")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c10"] = df_ptTotCat1.loc[("C","10-6+e_R")]["prop"]*df_TelePostoatu["viag_1posto"]'''
        #copia Telefonia para novo banco
        df_novoTele = pd.concat([df_novoTele, df_TelePostoatu], ignore_index=True, join='inner')

    elif (postoatu not in lista_postos_tele) and (postoatu in lista_postos_OD): # se tem o posto so na OD:
        #simplesmente acrescenta a OD na base de dados
        fat_corr = 0.5 #fator de correcao para ajuste da dupla contagem OD + Telefonia
        #Autos
        df_ODPostoatu = df_OD.loc[(df_OD["AutoCam"]=="A")&(df_OD["POSTO"]==postoatu)].copy()

        #prepara e insere registros da OD no novo banco
        df_ODPostoatu=df_ODPostoatu.rename(columns={'ZONA_ORIG':'origem','ZONA_DEST':'destino','CATEGORIA_32':'veiculo_tipo','FAT_EXP_DIA_SEM_DUPCTG':'viag_1posto','POSTO':'posto' })
        for j in range(32):
            if j<20:
                try:
                    df_ODPostoatu[classesEmme[j]] =  df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']==categorias[j],"viag_1posto"]*fat_corr
                except:
                    df_ODPostoatu[classesEmme[j]] = 0
            else:
                df_ODPostoatu[classesEmme[j]] = 0
        '''
        df_ODPostoatu["c1"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="1-BAIXA_RENDA","viag_1posto"] * fat_corr
        df_ODPostoatu["c2"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="2-MEDIA_RENDA","viag_1posto"] * fat_corr
        df_ODPostoatu["c3"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="3-ALTA_RENDA","viag_1posto"] * fat_corr
        df_ODPostoatu["c4"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="4-BAIXA_FREQ","viag_1posto"] * fat_corr
        df_ODPostoatu["c5"] = 0
        df_ODPostoatu["c6"] = 0
        df_ODPostoatu["c7"] = 0
        df_ODPostoatu["c8"] = 0
        df_ODPostoatu["c9"] = 0
        df_ODPostoatu["c10"] = 0'''

        df_novoTele = pd.concat([df_novoTele, df_ODPostoatu], ignore_index=True, join='inner')

        #Cam
        df_ODPostoatu = df_OD.loc[(df_OD["AutoCam"]=="C")&(df_OD["POSTO"]==postoatu)].copy()

        #prepara e insere registros da OD no novo banco
        df_ODPostoatu=df_ODPostoatu.rename(columns={'ZONA_ORIG':'origem','ZONA_DEST':'destino','CATEGORIA_32':'veiculo_tipo','FAT_EXP_DIA_SEM_DUPCTG':'viag_1posto','POSTO':'posto' })
        for j in range(32):
            if j<20:
                df_ODPostoatu[classesEmme[j]] = 0
            else:
                try:
                    df_ODPostoatu[classesEmme[j]] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']==categorias[j],"viag_1posto"]*fat_corr
                except:
                    df_ODPostoatu[classesEmme[j]] = 0

        '''df_ODPostoatu["c1"] = 0
        df_ODPostoatu["c2"] = 0
        df_ODPostoatu["c3"] = 0
        df_ODPostoatu["c4"] = 0
        df_ODPostoatu["c5"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="5-2_3e_NR","viag_1posto"] * fat_corr
        df_ODPostoatu["c6"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="6-2_3e_R","viag_1posto"] * fat_corr
        df_ODPostoatu["c7"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="7-4_5e_NR","viag_1posto"] * fat_corr
        df_ODPostoatu["c8"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="8-4_5e_R","viag_1posto"] * fat_corr
        df_ODPostoatu["c9"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="9-6+e_NR","viag_1posto"] * fat_corr
        df_ODPostoatu["c10"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="10-6+e_R","viag_1posto"] * fat_corr'''

        df_novoTele = pd.concat([df_novoTele, df_ODPostoatu], ignore_index=True, join='inner')

#df_novoTele.to_csv(arqsai_novodb)
'''
df_matrizesFinaisAuto = pd.pivot_table(df_novoTele, values=['c1','c2','c3','c4'], index=['origem','destino'], aggfunc="sum")
df_matrizesFinaisCam =  pd.pivot_table(df_novoTele, values=['c5','c6','c7','c8','c9','c10'], index=['origem','destino'], aggfunc="sum")

df_matrizesFinaisAuto.to_csv(arqsai_matrizes1)
df_matrizesFinaisCam.to_csv(arqsai_matrizes2)
'''
with open(arqsai_matrizes1,'w') as matout:
    matout.write("t matrices\n")

nummat=100
cnt=0
for classe in classesEmme:
    with open(arqsai_matrizes1,'a') as matout:
        matout.write('a mf'+str(nummat)+' mf 0 "Matriz Tel+OD '+categorias[cnt]+'"\n' )
    #pd.pivot_table(df_novoTele, values=[classe], index=['origem','destino'], aggfunc="sum").to_csv(arqsai_matrizes1, header=False, mode='a')
    df_matout = pd.pivot_table(df_novoTele, values=[classe], index=['origem','destino'], aggfunc="sum") #.apply(lambda x: x.index.set_levels(' '+x.index.levels[0].astype(str),level=0))
    #print(df_matout.columns)
    df_matout = df_matout[df_matout[classe] != 0].apply(lambda x: '%.15f' % x, axis=1)  #tira os zeros e formata para nao ter notacao de engenharia
    df_matout.index = [(' '+str(x),y) for x,y in df_matout.index]
    df_matout.to_csv(arqsai_matrizes1, header=False, mode='a')
    nummat+=1
    cnt+=1
'''
with open(arqsai_matrizes1+".tmp", "w") as arqsaida:
    with open(arqsai_matrizes1, "r") as arqin:
        for line in arqin:
            if line[0] in ["a","t"]:
                arqsaida.write(line)
            else:
                arqsaida.write(" "+line)
os.replace(arqsai_matrizes1+".tmp",arqsai_matrizes1)
'''