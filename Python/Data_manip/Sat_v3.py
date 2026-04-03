#
#Script para complementar informações faltantes nos SATs da Ecovias
#Eduardo Germani
#
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import xgboost as xgb
from sklearn.metrics import mean_squared_error
from openpyxl import load_workbook
from openpyxl.drawing.image import Image

def create_features(df, label):
    """
    Create time series features based on time series index.
    """
    df = df.copy()
    target_map = df['VOLUME'].to_dict()

    df['hour'] = df.index.hour
    df['dayofweek'] = df.index.dayofweek
    df['quarter'] = df.index.quarter
    df['month'] = df.index.month
    df['year'] = df.index.year
    df['dayofyear'] = df.index.dayofyear
    df['dayofmonth'] = df.index.day
    df['weekofyear'] = df.index.isocalendar().week.astype('int64')
    df['lag1h'] = (df.index - pd.Timedelta(1, "h")).map(target_map)
    df['lag2h'] = (df.index - pd.Timedelta(2, "h")).map(target_map)
    df['lag3h'] = (df.index - pd.Timedelta(3, "h")).map(target_map)
    df['lag4h'] = (df.index - pd.Timedelta(4, "h")).map(target_map)
    df['lag5h'] = (df.index - pd.Timedelta(5, "h")).map(target_map)
    df['lag6h'] = (df.index - pd.Timedelta(6, "h")).map(target_map)
    df['lag1d'] = (df.index - pd.Timedelta(1, "d")).map(target_map)
    df['lag1w'] = (df.index - pd.Timedelta(1, "w")).map(target_map)
    df['lag1a'] = (df.index - pd.Timedelta('365 days')).map(target_map)

    X = df[['hour','dayofweek','quarter','month','year',
           'dayofyear','dayofmonth','weekofyear', 'FERIADO', 'lag1h', 'lag2h', 'lag3h', 'lag4h', 'lag5h', 'lag6h', 'lag1d', 'lag1w', 'lag1a']]
    #Obs: O campo Feriado foi entrado na mao, e tem 1 para feriado e 2 para ponte.
    if label:
        y = df[label]
        return X, y
    return X

def mean_absolute_percentage_error(y_true, y_pred): 
    """Calculates MAPE given y_true and y_pred"""
    y_true, y_pred = np.array(y_true), np.array(y_pred)
    return np.mean(np.abs((y_true - y_pred) / y_true)) * 100

#define esquema de cor dos gráficos
color_pal = sns.color_palette()
plt.style.use('fivethirtyeight')

# Define arquivos de dados de entrada
filein2022 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\CONTAGEM SAT ECOVIAS 2022.csv"
filein2023 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\CONTAGEM SAT ECOVIAS 2023.csv"
fileinFeriados = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\Feriados.csv"

#Define arquivo de saída
fileout = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\CONTAGEM SAT ECOVIAS 2023-ESTIMADO_2.xlsx"
chart_image1 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\charchart_image1.png"
chart_image2 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\charchart_image2.png"
chart_image3 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\charchart_image3.png"
chart_image4 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\charchart_image4.png"
chart_image5 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\charchart_image5.png"
chart_image6 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\charchart_image6.png"

df2022 = pd.read_csv(filein2022, sep=";") # ,parse_dates=[['DATA', 'HORÁRIO']])
df2023 = pd.read_csv(filein2023, sep=";") # ,parse_dates=[['DATA', 'HORÁRIO']])
dfFeriados = pd.read_csv(fileinFeriados, sep=";") # ,parse_dates=[['DATA', 'HORÁRIO']])

dfFeriados["DATA"] = pd.to_datetime(dfFeriados.DATA.astype(str), format="%d/%m/%Y")

df = pd.concat([df2022, df2023], ignore_index=True)

#converte data de str para datatime
df = df.astype({"DATA":"datetime64[ns]"})

#Agrega pistas transformando os dados em horário por secao de via(posto/sentido).
dfhora = df.groupby(["DESCRICAO","DATA","HORÁRIO"]).sum(numeric_only=True).reset_index()
#dfhora.loc[dfhora["VOLUME"] == 0, "HORA_ZERADA"] = 1
dfhora = dfhora.merge(dfFeriados[["DATA","FERIADO"]],how="left",left_on="DATA",right_on="DATA") #.drop(columns=['DATA1'])
#dfhora.loc[dfhora.DATA=="02/01/2023"].head()
dfhora["DATAHORA"] = pd.to_datetime(dfhora["DATA"].astype(str) + dfhora["HORÁRIO"].astype(str), format="%Y-%m-%d%H:%M:%S")
dfhora = dfhora.set_index('DATAHORA')

# Create Excel file 
with pd.ExcelWriter(fileout, engine='openpyxl') as writer:
    for posto in dfhora["DESCRICAO"].unique():
        print(posto)
        df = dfhora.loc[dfhora["DESCRICAO"]==posto]

        #cria dataframe de treino e de teste
        df_train = df.loc[df["VOLUME"]!=0].copy()
        df_test = df.loc[df["VOLUME"]==0].copy()
        df_predict = df.copy()

        #plota grafico de treino e teste
        fig, ax = plt.subplots(figsize=(15, 5))
        df_train["VOLUME"].plot(ax=ax, label='Training Set', title='Data Train/Test Split')
        df_test["VOLUME"].plot(ax=ax, label='Test Set')
        #ax.axvline('01-01-2022', color='black', ls='--')
        ax.legend(['Training Set', 'Test Set'])
        plt.savefig(chart_image1, bbox_inches='tight')
        plt.close()

        #plota histograma
        ax = df['VOLUME'].plot(kind='hist', bins=50)
        fig = ax.get_figure()
        fig.savefig(chart_image2, bbox_inches='tight')


        #cria colunas de series temporais
        X_Auto_train, y_Auto_train = create_features(df_train, label='VOLUME_AUTO')
        X_Auto_test, y_Auto_test = create_features(df_test, label='VOLUME_AUTO')
        X_Auto_predict, y_Auto_predict = create_features(df_predict, label='VOLUME_AUTO')

        X_Com_train, y_Com_train = create_features(df_train, label='VOLUME_COMERCIAL')
        X_Com_test, y_Com_test = create_features(df_test, label='VOLUME_COMERCIAL')
        X_Com_predict, y_Com_predict = create_features(df_predict, label='VOLUME_COMERCIAL')

        #Calibra modelo para Automóveis
        reg = xgb.XGBRegressor(n_estimators=1000)
        reg.fit(X_Auto_train, y_Auto_train,
                eval_set=[(X_Auto_train, y_Auto_train),(X_Auto_test, y_Auto_test)],
            verbose=100) # Change verbose to True if you want to see it train    

        #plota figura de ranking de importancia para automoveis
        ax = xgb.plot_importance(reg, height=0.9) 
        fig = ax.get_figure()
        fig.savefig(chart_image3, bbox_inches='tight')

        #Calibra modelo para Comerciais
        regC = xgb.XGBRegressor(n_estimators=1000)
        regC.fit(X_Com_train, y_Com_train,
                eval_set=[(X_Com_train, y_Com_train),(X_Com_test, y_Com_test)],
            verbose=100) # Change verbose to True if you want to see it train
        
        #plota figura de ranking de importancia para automoveis
        ax = xgb.plot_importance(reg, height=0.9) 
        fig = ax.get_figure()
        fig.savefig(chart_image4, bbox_inches='tight')

        #Gera estimativas (roda os modelos)
        df_train['VolumeAutos_hat'] = reg.predict(X_Auto_train)
        df_test['VolumeAutos_hat'] = reg.predict(X_Auto_test)
        df_predict['VolumeAutos_hat'] = reg.predict(X_Auto_predict)

        df_train['VolumeComerciais_hat'] = regC.predict(X_Com_train)
        df_test['VolumeComerciais_hat'] = regC.predict(X_Com_test)
        df_predict['VolumeComerciais_hat'] = regC.predict(X_Com_predict)

        #Plota grafico comparativo - Automoveis
        ax = df_predict[['VOLUME_AUTO','VolumeAutos_hat']].plot(figsize=(15, 5))
        fig = ax.get_figure()
        fig.savefig(chart_image5, bbox_inches='tight')

        #Plota grafico comparativo - Comerciais
        ax = df_predict[['VOLUME_COMERCIAL','VolumeComerciais_hat']].plot(figsize=(15, 5))
        fig = ax.get_figure()
        fig.savefig(chart_image6, bbox_inches='tight')

        #Salva DF no excel
        df_predict.to_excel(writer, sheet_name=posto, startrow=0, startcol=0, index=True)

        #Salva figuras no excel
        book = load_workbook(fileout)
        ws = book[posto]
        #img = Image(chart_image1)
        ws.add_image(Image(chart_image1), 'M1')
        ws.add_image(Image(chart_image1), 'M20')
        ws.add_image(Image(chart_image1), 'M40')
        ws.add_image(Image(chart_image1), 'M60')
        ws.add_image(Image(chart_image1), 'M80')
        ws.add_image(Image(chart_image1), 'M100')

        book.save(fileout)
