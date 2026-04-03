import pandas as pd

df_demBase = pd.read_csv(r'D:\TTC\ProjetosAtivos\BIDS02\editaMatrizes\MatrizesCustos\BD_demanda_base.csv', sep=';')
df_demInter = pd.read_csv(r'D:\TTC\ProjetosAtivos\BIDS02\editaMatrizes\MatrizesCustos\BD_demanda_Inter.csv', sep=';')
df_custos = pd.read_csv(r'D:\TTC\ProjetosAtivos\BIDS02\editaMatrizes\MatrizesCustos\BD_custos_Inter.csv', sep=';')
df_calibBase = pd.read_csv(r'D:\TTC\ProjetosAtivos\BIDS02\editaMatrizes\MatrizesCustos\BD_calib_base.csv', sep=';')
df_calibInter = pd.read_csv(r'D:\TTC\ProjetosAtivos\BIDS02\editaMatrizes\MatrizesCustos\BD_calib_Inter.csv', sep=';')
df_len = pd.read_csv(r'D:\TTC\ProjetosAtivos\BIDS02\editaMatrizes\MatrizesCustos\BD_length.csv', sep=';')

#renomeia coluna
df_demBase = df_demBase.rename(columns={'Valor':'Demanda'})
df_demInter = df_demInter.rename(columns={'Valor':'Demanda'})

#tira duplicados e renomeia coluna
df_custos = df_custos.drop_duplicates(subset=['produto','chave'], keep='first').rename(columns={'Valor':'Frete'})
df_calibBase = df_calibBase.drop_duplicates(subset=['produto','chave'], keep='first').rename(columns={'Valor':'Calib'})
df_calibInter = df_calibInter.drop_duplicates(subset=['produto','chave'], keep='first').rename(columns={'Valor':'Calib'})
df_len = df_len.drop_duplicates(subset=['produto','chave'], keep='first').rename(columns={'Valor':'Len'})

#merge
df_demBase = pd.merge(df_demBase, df_len[['produto','chave','Len']], how='left', on=['produto','chave'])
df_demBase = pd.merge(df_demBase, df_custos[['produto','chave','Frete']], how='left', on=['produto','chave'])
df_demBase = pd.merge(df_demBase, df_calibBase[['produto','chave','Calib']], how='left', on=['produto','chave'])

df_demInter = pd.merge(df_demInter, df_len[['produto','chave','Len']], how='left', on=['produto','chave'])
df_demInter = pd.merge(df_demInter, df_custos[['produto','chave','Frete']], how='left', on=['produto','chave'])
df_demInter = pd.merge(df_demInter, df_calibInter[['produto','chave','Calib']], how='left', on=['produto','chave'])

#salva
df_demBase.to_csv(r'D:\TTC\ProjetosAtivos\BIDS02\editaMatrizes\MatrizesCustos\BD_demanda_base_completo.csv', sep=';', index=False)
df_demInter.to_csv(r'D:\TTC\ProjetosAtivos\BIDS02\editaMatrizes\MatrizesCustos\BD_demanda_Inter_completo.csv', sep=';', index=False)
