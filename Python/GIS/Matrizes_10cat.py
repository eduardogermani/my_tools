import pandas as pd
import numpy as np
from tqdm import tqdm

arqentTele_path = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\OD Telefonia\RECEBIDO\20231116_mar2023-SS\20231116_mar2023\matriz\odmatrix.csv"
arqentOD_path = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Tabelas\PesquisasOD\OD-AutoCam1.csv"
arqsai_novodb = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Tabelas\PesquisasOD\Tele_e_OD.csv"
arqsai_matrizes1 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Tabelas\PesquisasOD\MatrizesTele_e_OD_AUTOS.csv"
arqsai_matrizes2 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\IFCO_03_ET_RPaulistas\TEC\Tabelas\PesquisasOD\MatrizesTele_e_OD_CAM.csv"
pd.options.display.max_columns = None
pd.options.display.float_format = '{:.0f}'.format

df_Tele = pd.read_csv(arqentTele_path, delimiter="|")
df_OD = pd.read_csv(arqentOD_path, delimiter=";")

filter_col = [col for col in df_Tele if col.startswith('SL_')]
df_Tele['Num_atrav']=df_Tele[filter_col].ne(0).sum(axis=1)
df_Tele['viag_1posto'] = df_Tele.vei_viagens / df_Tele.Num_atrav

categorias=('1-BAIXA_RENDA','2-MEDIA_RENDA','3-ALTA_RENDA','4-BAIXA_FREQ','5-2_3e_NR','6-2_3e_R','7-4_5e_NR','8-4_5e_R','9-6+e_NR','10-6+e_R')
classesEmme = ('c1','c2','c3','c4','c5','c6','c7','c8','c9','c10')

lista_postos_tele = [posto.removeprefix('SL_') for posto in filter_col]
lista_postos_OD = pd.unique(df_OD["POSTO"]).tolist()
lista_postos_tot = list(set(lista_postos_tele+lista_postos_OD))
lista_negra = []
#lista_negra = ['P101A','P102A','P105','P113','P401','P402','P403','P404','P405','P406','P407','P501','P502','P513']

lista_postos_tot = ['P105']
lista_postos_tot = [x for x in lista_postos_tot if x not in lista_negra] #retira do processamento os postos da lista negra
tqdm_lista_postos_tot=tqdm(lista_postos_tot)

#lista_postos_OD = ['P101A','P102A','P103','P104','P105','P106','P107','P108','P110','P111','P113','P201','P203','P301','P302','P303','P304','P401','P402','P403','P404','P405','P406','P407','P501','P502','P503','P504','P506','P507','P508','P509','P510','P511','P513']

df_novoTele = pd.DataFrame(columns=['origem','destino','veiculo_tipo','vei_viagens','Num_atrav','viag_1posto','posto','c1','c2','c3','c4','c5','c6','c7','c8','c9','c10'])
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
        numregOD = df_ODPostoatu['FAT_EXP_DIA'].count()
        numviagOD = df_ODPostoatu['FAT_EXP_DIA'].sum()

        #Calcula fatores de ajuste do fator de expansao
        fat_aj_tele = numregTele / (numregTele+numregOD)
        fat_aj_OD = numviagTele*(1-fat_aj_tele) / numviagOD

        #Calcula proporcoes por categoria da OD para ser aplicano na telefonia
        df_ptTot1 = pd.pivot_table(df_ODPostoatu, values="FAT_EXP_DIA", index=['AutoCam'], aggfunc="sum") #totais de viagem de autos e caminhoes
        df_ptTotCat1 = pd.pivot_table(df_ODPostoatu, values="FAT_EXP_DIA", index=['AutoCam','CATEGORIA'], aggfunc="sum") #totais de viagem por categoria
        merged_df = df_ptTotCat1.merge(df_ptTot1[['FAT_EXP_DIA']], left_on='AutoCam', right_index=True)
        df_ptTotCat1['prop'] = merged_df['FAT_EXP_DIA_x'] / merged_df['FAT_EXP_DIA_y']

        #prepara e insere registros da telefonia no novo banco
        df_TelePostoatu["posto"] = postoatu
        df_TelePostoatu["c1"] = df_ptTotCat1.loc[("A","1-BAIXA_RENDA")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c2"] = df_ptTotCat1.loc[("A","2-MEDIA_RENDA")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c3"] = df_ptTotCat1.loc[("A","3-ALTA_RENDA")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c4"] = df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c5"] = 0
        df_TelePostoatu["c6"] = 0
        df_TelePostoatu["c7"] = 0
        df_TelePostoatu["c8"] = 0
        df_TelePostoatu["c9"] = 0
        df_TelePostoatu["c10"] = 0
        #copia Telefonia para novo banco
        df_novoTele = pd.concat([df_novoTele, df_TelePostoatu], ignore_index=True, join='inner')

        #prepara e insere registros da OD no novo banco
        df_ODPostoatu=df_ODPostoatu.rename(columns={'ZONA_ORIG':'origem','ZONA_DEST':'destino','CATEGORIA':'veiculo_tipo','FAT_EXP_DIA':'viag_1posto','POSTO':'posto' })
        df_ODPostoatu["c1"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="1-BAIXA_RENDA","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c2"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="2-MEDIA_RENDA","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c3"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="3-ALTA_RENDA","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c4"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="4-BAIXA_FREQ","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c5"] = 0
        df_ODPostoatu["c6"] = 0
        df_ODPostoatu["c7"] = 0
        df_ODPostoatu["c8"] = 0
        df_ODPostoatu["c9"] = 0
        df_ODPostoatu["c10"] = 0

        df_novoTele = pd.concat([df_novoTele, df_ODPostoatu], ignore_index=True, join='inner')

        #print(df_novoTele.tail(10))
    
        #Cam
        df_TelePostoatu = df_Tele.loc[(df_Tele["veiculo_tipo"]=="frete")&(df_Tele[columnatu]>0)].copy()
        numregTele = df_TelePostoatu['viag_1posto'].count()
        numviagTele = df_TelePostoatu['viag_1posto'].sum()

        df_ODPostoatu = df_OD.loc[(df_OD["AutoCam"]=="C")&(df_OD["POSTO"]==postoatu)].copy()
        numregOD = df_ODPostoatu['FAT_EXP_DIA'].count()
        numviagOD = df_ODPostoatu['FAT_EXP_DIA'].sum()

        #Calcula fatores de ajuste do fator de expansao
        fat_aj_tele = numregTele / (numregTele+numregOD)
        fat_aj_OD = numviagTele*(1-fat_aj_tele) / numviagOD

        #Calcula proporcoes por categoria da OD para ser aplicano na telefonia
        df_ptTot1 = pd.pivot_table(df_ODPostoatu, values="FAT_EXP_DIA", index=['AutoCam'], aggfunc="sum") #totais de viagem de autos e caminhoes
        df_ptTotCat1 = pd.pivot_table(df_ODPostoatu, values="FAT_EXP_DIA", index=['AutoCam','CATEGORIA'], aggfunc="sum") #totais de viagem por categoria
        merged_df = df_ptTotCat1.merge(df_ptTot1[['FAT_EXP_DIA']], left_on='AutoCam', right_index=True)
        df_ptTotCat1['prop'] = merged_df['FAT_EXP_DIA_x'] / merged_df['FAT_EXP_DIA_y']

        #prepara e insere registros da telefonia no novo banco
        df_TelePostoatu["posto"] = postoatu
        df_TelePostoatu["c1"] = 0
        df_TelePostoatu["c2"] = 0
        df_TelePostoatu["c3"] = 0
        df_TelePostoatu["c4"] = 0
        df_TelePostoatu["c5"] = df_ptTotCat1.loc[("C","5-2_3e_NR")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c6"] = df_ptTotCat1.loc[("C","6-2_3e_R")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c7"] = df_ptTotCat1.loc[("C","7-4_5e_NR")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c8"] = df_ptTotCat1.loc[("C","8-4_5e_R")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c9"] = df_ptTotCat1.loc[("C","9-6+e_NR")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        df_TelePostoatu["c10"] = df_ptTotCat1.loc[("C","10-6+e_R")]["prop"]*df_TelePostoatu["viag_1posto"]*fat_aj_tele
        #copia Telefonia para novo banco
        df_novoTele = pd.concat([df_novoTele, df_TelePostoatu], ignore_index=True, join='inner')

        #prepara e insere registros da OD no novo banco
        df_ODPostoatu=df_ODPostoatu.rename(columns={'ZONA_ORIG':'origem','ZONA_DEST':'destino','CATEGORIA':'veiculo_tipo','FAT_EXP_DIA':'viag_1posto','POSTO':'posto' })
        df_ODPostoatu["c1"] = 0
        df_ODPostoatu["c2"] = 0
        df_ODPostoatu["c3"] = 0
        df_ODPostoatu["c4"] = 0
        df_ODPostoatu["c5"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="5-2_3e_NR","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c6"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="6-2_3e_R","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c7"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="7-4_5e_NR","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c8"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="8-4_5e_R","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c9"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="9-6+e_NR","viag_1posto"]*fat_aj_OD
        df_ODPostoatu["c10"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="10-6+e_R","viag_1posto"]*fat_aj_OD

        df_novoTele = pd.concat([df_novoTele, df_ODPostoatu], ignore_index=True, join='inner')

    elif (postoatu in lista_postos_tele) and (postoatu not in lista_postos_OD): # se tem o posto so na telefonia:
        #pega proporcao das categorias globais da OD
        #Autos
        df_TelePostoatu = df_Tele.loc[(df_Tele["veiculo_tipo"]=="passageiros")&(df_Tele[columnatu]>0)].copy()

        #prepara proporcoes globais da OD
        df_ptTot1 = pd.pivot_table(df_OD, values="FAT_EXP_DIA", index=['AutoCam'], aggfunc="sum")
        df_ptTotCat1 = pd.pivot_table(df_OD, values="FAT_EXP_DIA", index=['AutoCam','CATEGORIA'], aggfunc="sum")
        merged_df = df_ptTotCat1.merge(df_ptTot1[['FAT_EXP_DIA']], left_on='AutoCam', right_index=True)
        df_ptTotCat1['prop'] = merged_df['FAT_EXP_DIA_x'] / merged_df['FAT_EXP_DIA_y']

        #prepara e insere registros da telefonia no novo banco
        df_TelePostoatu["posto"] = postoatu
        df_TelePostoatu["c1"] = df_ptTotCat1.loc[("A","1-BAIXA_RENDA")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c2"] = df_ptTotCat1.loc[("A","2-MEDIA_RENDA")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c3"] = df_ptTotCat1.loc[("A","3-ALTA_RENDA")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c4"] = df_ptTotCat1.loc[("A","4-BAIXA_FREQ")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c5"] = 0
        df_TelePostoatu["c6"] = 0
        df_TelePostoatu["c7"] = 0
        df_TelePostoatu["c8"] = 0
        df_TelePostoatu["c9"] = 0
        df_TelePostoatu["c10"] = 0
        #copia Telefonia para novo banco
        df_novoTele = pd.concat([df_novoTele, df_TelePostoatu], ignore_index=True, join='inner')

        #Cam
        df_TelePostoatu = df_Tele.loc[(df_Tele["veiculo_tipo"]=="frete")&(df_Tele[columnatu]>0)].copy()

        #prepara e insere registros da telefonia no novo banco
        df_TelePostoatu["posto"] = postoatu
        df_TelePostoatu["c1"] = 0
        df_TelePostoatu["c2"] = 0
        df_TelePostoatu["c3"] = 0
        df_TelePostoatu["c4"] = 0
        df_TelePostoatu["c5"] = df_ptTotCat1.loc[("C","5-2_3e_NR")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c6"] = df_ptTotCat1.loc[("C","6-2_3e_R")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c7"] = df_ptTotCat1.loc[("C","7-4_5e_NR")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c8"] = df_ptTotCat1.loc[("C","8-4_5e_R")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c9"] = df_ptTotCat1.loc[("C","9-6+e_NR")]["prop"]*df_TelePostoatu["viag_1posto"]
        df_TelePostoatu["c10"] = df_ptTotCat1.loc[("C","10-6+e_R")]["prop"]*df_TelePostoatu["viag_1posto"]
        #copia Telefonia para novo banco
        df_novoTele = pd.concat([df_novoTele, df_TelePostoatu], ignore_index=True, join='inner')

    elif (postoatu not in lista_postos_tele) and (postoatu in lista_postos_OD): # se tem o posto so na OD:
        #simplesmente acrescenta a OD na base de dados
        fat_corr = 0.5 #fator de correcao para ajuste da dupla contagem OD + Telefonia
        #Autos
        df_ODPostoatu = df_OD.loc[(df_OD["AutoCam"]=="A")&(df_OD["POSTO"]==postoatu)].copy()

        #prepara e insere registros da OD no novo banco
        df_ODPostoatu=df_ODPostoatu.rename(columns={'ZONA_ORIG':'origem','ZONA_DEST':'destino','CATEGORIA':'veiculo_tipo','FAT_EXP_DIA':'viag_1posto','POSTO':'posto' })
        df_ODPostoatu["c1"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="1-BAIXA_RENDA","viag_1posto"] * fat_corr
        df_ODPostoatu["c2"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="2-MEDIA_RENDA","viag_1posto"] * fat_corr
        df_ODPostoatu["c3"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="3-ALTA_RENDA","viag_1posto"] * fat_corr
        df_ODPostoatu["c4"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="4-BAIXA_FREQ","viag_1posto"] * fat_corr
        df_ODPostoatu["c5"] = 0
        df_ODPostoatu["c6"] = 0
        df_ODPostoatu["c7"] = 0
        df_ODPostoatu["c8"] = 0
        df_ODPostoatu["c9"] = 0
        df_ODPostoatu["c10"] = 0

        df_novoTele = pd.concat([df_novoTele, df_ODPostoatu], ignore_index=True, join='inner')

        #Cam
        df_ODPostoatu = df_OD.loc[(df_OD["AutoCam"]=="C")&(df_OD["POSTO"]==postoatu)].copy()

        #prepara e insere registros da OD no novo banco
        df_ODPostoatu=df_ODPostoatu.rename(columns={'ZONA_ORIG':'origem','ZONA_DEST':'destino','CATEGORIA':'veiculo_tipo','FAT_EXP_DIA':'viag_1posto','POSTO':'posto' })
        df_ODPostoatu["c1"] = 0
        df_ODPostoatu["c2"] = 0
        df_ODPostoatu["c3"] = 0
        df_ODPostoatu["c4"] = 0
        df_ODPostoatu["c5"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="5-2_3e_NR","viag_1posto"] * fat_corr
        df_ODPostoatu["c6"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="6-2_3e_R","viag_1posto"] * fat_corr
        df_ODPostoatu["c7"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="7-4_5e_NR","viag_1posto"] * fat_corr
        df_ODPostoatu["c8"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="8-4_5e_R","viag_1posto"] * fat_corr
        df_ODPostoatu["c9"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="9-6+e_NR","viag_1posto"] * fat_corr
        df_ODPostoatu["c10"] = df_ODPostoatu.loc[df_ODPostoatu['veiculo_tipo']=="10-6+e_R","viag_1posto"] * fat_corr

        df_novoTele = pd.concat([df_novoTele, df_ODPostoatu], ignore_index=True, join='inner')

#df_novoTele.to_csv(arqsai_novodb)
'''
df_matrizesFinaisAuto = pd.pivot_table(df_novoTele, values=['c1','c2','c3','c4'], index=['origem','destino'], aggfunc="sum")
df_matrizesFinaisCam =  pd.pivot_table(df_novoTele, values=['c5','c6','c7','c8','c9','c10'], index=['origem','destino'], aggfunc="sum")

df_matrizesFinaisAuto.to_csv(arqsai_matrizes1)
df_matrizesFinaisCam.to_csv(arqsai_matrizes2)
'''
with open(arqsai_matrizes1,'w') as matout:
    matout.write("t matrices\nd mf80\nd mf81\nd mf82\nd mf83\nd mf84\nd mf85\nd mf86\nd mf87\nd mf88\nd mf89\n")

nummat=80
for classe in classesEmme:
    with open(arqsai_matrizes1,'a') as matout:
        matout.write('a mf'+str(nummat)+' mf 0 "Matriz Tel+OD '+categorias[nummat-80]+'"\n' )
    #pd.pivot_table(df_novoTele, values=[classe], index=['origem','destino'], aggfunc="sum").to_csv(arqsai_matrizes1, header=False, mode='a')
    df_matout = pd.pivot_table(df_novoTele, values=[classe], index=['origem','destino'], aggfunc="sum") #.apply(lambda x: x.index.set_levels(' '+x.index.levels[0].astype(str),level=0))
    df_matout.to_csv(arqsai_matrizes1, header=False, mode='a')
    nummat+=1

