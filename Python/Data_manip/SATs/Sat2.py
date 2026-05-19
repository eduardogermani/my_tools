import pandas as pd
import matplotlib.pyplot as plt
import numpy as np # linear algebra
import xgboost as xgb
from xgboost import plot_importance, plot_tree
from sklearn.metrics import mean_squared_error, mean_absolute_error
from tqdm import tqdm
import warnings

def create_features(df, label=None):
    """
    Creates time series features from datetime index
    """
    df['date'] = df.index
    #df['hour'] = df['Datetime'].dt.hour
    df['hour'] = df.index.hour
    df['dayofweek'] = df['date'].dt.isocalendar().day.astype("int") #dayofweek
    df['quarter'] = df['date'].dt.quarter
    df['month'] = df['date'].dt.month
    df['year'] = df['date'].dt.year
    df['dayofyear'] = df['date'].dt.dayofyear
    df['dayofmonth'] = df['date'].dt.day
    df['weekofyear'] = df['date'].dt.isocalendar().day.astype("int") #weekofyear
    
    X = df[['hour','dayofweek','quarter','month','year',
           'dayofyear','dayofmonth','weekofyear', 'FERIADO']]
    
    #Obs: O campo Feriado foi entrado na mao, e tem 1 para feriado e 2 para ponte.

    if label:
        y = df[label]
        return X, y
    return X

warnings.filterwarnings('ignore')
#arquivos de dados
filein2022 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\CONTAGEM SAT ECOVIAS 2022.csv"
filein2023 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\CONTAGEM SAT ECOVIAS 2023.csv"
fileinFeriados = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\Feriados.csv"

#arquivo de saída
fileout2023 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\CONTAGEM SAT ECOVIAS 2023-ESTIMADO_2223a.csv"

df2022 = pd.read_csv(filein2022, sep=";", parse_dates=[0], dayfirst=True) # ,parse_dates=[['DATA', 'HORÁRIO']])
df2023 = pd.read_csv(filein2023, sep=";", parse_dates=[0], dayfirst=True) # ,parse_dates=[['DATA', 'HORÁRIO']])
dfFeriados = pd.read_csv(fileinFeriados, sep=";", parse_dates=[0], dayfirst=True) # ,parse_dates=[['DATA', 'HORÁRIO']])

#dfFeriados["DATA"] = pd.to_datetime(dfFeriados.DATA.astype(str), format="%d/%m/%Y")

df = pd.concat([df2022, df2023], ignore_index=True)

#converte data em str para datatime
df = df.astype({"DATA":"datetime64[ns]"})
df["DESCRSENT"] = df["DESCRICAO"] + "-" + df["NOME_FAIXA"].str[:2]
#dfFeriados = dfFeriados.astype({"DATA":"datetime64[ns]"})


#dfhora.loc[dfhora["VOLUME_AUTO"] == 0, "ZERADO"] = 1

#Agrega faixas transformando os dados em horário por secao (posto/sentido).
dfhora = df.groupby(["DESCRSENT","DATA","HORÁRIO"]).sum(numeric_only=True).reset_index()
dfhora.loc[dfhora["VOLUME"] == 0, "HORA_ZERADA"] = 1
dfhora = dfhora.merge(dfFeriados[["DATA","FERIADO"]],how="left",left_on="DATA",right_on="DATA") #.drop(columns=['DATA1'])
#postosentido = dfhora["DESCRICAO"].unique()
tqdm_postosentido=tqdm(dfhora["DESCRSENT"].unique())

#tqdm_postosentido=tqdm(["SAT_01 KM 013.050 SUL SP160-NE"])

primeira = True
for ps in tqdm_postosentido:
    tqdm_postosentido.set_description(f'posto {ps}')

    #Filtro de data para o modelo
    #split_date_ini = '2023-01-01 00:00:00'
    #split_date_fim = '2024-01-01 00:00:00'
    split_date_ini = '01/01/2022'
    split_date_fim = '31/12/2023'


    #prepara df para previsão
    dfp = dfhora.loc[(dfhora["DESCRSENT"]==ps) & (dfhora["DATA"] >= split_date_ini) & (dfhora["DATA"] <= split_date_fim),["DESCRSENT","DATA","HORÁRIO","VOLUME_AUTO","VOLUME_COMERCIAL","VOLUME_MOTOS","FERIADO"]].copy()
    dfp["VOLUME_AUTO_ORIG"] = dfp["VOLUME_AUTO"]
    dfp["VOLUME_COMERCIAL_ORIG"] = dfp["VOLUME_COMERCIAL"]
    dfp["VOLUME_AUTO"] = dfp["VOLUME_AUTO"].replace(0, np.nan)
    dfp["VOLUME_COMERCIAL"] = dfp["VOLUME_COMERCIAL"].replace(0, np.nan)
    dfp["DATAHORA"] = pd.to_datetime(dfp["DATA"].astype(str) +" "+ dfp["HORÁRIO"], format="%Y-%m-%d %H:%M:%S")
    dfp = dfp.set_index("DATAHORA")

    #Calcula outliers de volume de motos (acontece muito de volume de outros veiculos serem computados como motos)
    q1 = dfp["VOLUME_MOTOS"].quantile(q=.25)
    q3 = dfp["VOLUME_MOTOS"].quantile(q=.75)
    iqr = q3-q1
    outlier_threshold_sup = q3+1.5*iqr

    #Zera volumes veiculares onde há motos acima do threshold
    dfp.loc[dfp["VOLUME_MOTOS"] > outlier_threshold_sup, "VOLUME_AUTO"] = np.nan
    dfp.loc[dfp["VOLUME_MOTOS"] > outlier_threshold_sup, "VOLUME_COMERCIAL"] = np.nan

    #Define train and test dfs
    df_train = dfp.copy().dropna()
    df_test = dfp.copy().dropna()
    df_predict = dfp.copy()
    #df_test = df.loc[df.index >= split_date].copy()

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
            early_stopping_rounds=50,
        verbose=False) # Change verbose to True if you want to see it train


    #Calibra modelo para Comerciais
    regC = xgb.XGBRegressor(n_estimators=1000)
    regC.fit(X_Com_train, y_Com_train,
            eval_set=[(X_Com_train, y_Com_train),(X_Com_test, y_Com_test)],
            early_stopping_rounds=50,
        verbose=False) # Change verbose to True if you want to see it train

    #Roda modelos
    #df_train['VolumeAutos_hat'] = reg.predict(X_Auto_train)
    #df_test['VolumeAutos_hat'] = reg.predict(X_Auto_test)
    df_predict['VolumeAutos_hat'] = reg.predict(X_Auto_predict)
    #resolve imputações negativas com interpolação
    df_predict['VolumeAutos_hat'] = df_predict['VolumeAutos_hat'].mask(df_predict['VolumeAutos_hat'] < 0, np.nan)
    df_predict['VolumeAutos_hat'] = df_predict['VolumeAutos_hat'].interpolate(method='linear')
    
    
    #df_train['VolumeComerciais_hat'] = regC.predict(X_Com_train)
    #df_test['VolumeComerciais_hat'] = regC.predict(X_Com_test)
    df_predict['VolumeComerciais_hat'] = regC.predict(X_Com_predict)
    #resolve imputações negativas com interpolação
    df_predict['VolumeComerciais_hat'] = df_predict['VolumeComerciais_hat'].mask(df_predict['VolumeComerciais_hat'] < 0, np.nan)
    df_predict['VolumeComerciais_hat'] = df_predict['VolumeComerciais_hat'].interpolate(method='linear')

    #Cria colunas finais
    df_predict['VolumeAutos_Final']     = df_predict['VOLUME_AUTO'].fillna(df_predict['VolumeAutos_hat'])
    df_predict['VolumeComerciais_Final']= df_predict['VOLUME_COMERCIAL'].fillna(df_predict['VolumeComerciais_hat'])

    #df_all = pd.concat([df_test, df_train], sort=False)
    #_ = df_train[['VOLUME_AUTO','VolumeAutos_hat']].plot(figsize=(15, 5))
    if primeira:
        df_predict.to_csv(fileout2023, index=False)
    else:
        df_predict.to_csv(fileout2023, mode='a', header=False, index=False)
    primeira = False

#
#
# Análise dos resultados
#
#
'''
_ = plot_importance(reg, height=0.9)

# Plot the forecast with the actuals
f, ax = plt.subplots(1)
f.set_figheight(5)
f.set_figwidth(15)
_ = df_train[['VolumeAutos_hat','VOLUME_AUTO']].plot(ax=ax,
                                              style=['-','.'])
ax.set_xbound(lower='01/01/2023', upper='01/31/2023')
ax.set_ylim(0, 10000)
plot = plt.suptitle('2023 Forecast vs Actuals')

mean_squared_error(y_true=df_train['VOLUME_AUTO'],
                   y_pred=df_train['VolumeAutos_hat'])

mean_absolute_error(y_true=df_test['VOLUME_AUTO'],
                   y_pred=df_test['VolumeAutos_hat'])

def mean_absolute_percentage_error(y_true, y_pred): 
    """Calculates MAPE given y_true and y_pred"""
    y_true, y_pred = np.array(y_true), np.array(y_pred)
    return np.mean(np.abs((y_true - y_pred) / y_true)) * 100

mean_absolute_percentage_error(y_true=df_test['VOLUME_AUTO'],
                   y_pred=df_test['VolumeAutos_hat'])


# look at best and worst and best predicted days
df_test['error'] = df_test['VOLUME_AUTO'] - df_test['VolumeAutos_hat']
df_test['abs_error'] = df_test['error'].apply(np.abs)
error_by_day = df_test.groupby(['year','month','dayofmonth']) \
    .mean()[['VOLUME_AUTO','VolumeAutos_hat','error','abs_error']]

# Over forecasted days
error_by_day.sort_values('error', ascending=True).head(10)

'''