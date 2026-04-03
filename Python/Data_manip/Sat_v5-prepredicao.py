import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import xgboost as xgb
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import TimeSeriesSplit, GridSearchCV
from openpyxl import load_workbook
from openpyxl.drawing.image import Image
import os
import warnings
import re
import datetime
import uuid

warnings.filterwarnings('ignore')

def create_features(df, label, use_imputed=False):
    """
    Create time series features based on time series index.
    """
    df = df.copy()
    if use_imputed:
        target_map = df[f'{label}_imputed'].to_dict()
    else:
        target_map = df[label].to_dict()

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

    X = df[['hour', 'dayofweek', 'quarter', 'month', 'year',
            'dayofyear', 'dayofmonth', 'weekofyear', 'FERIADO', 'lag1h', 'lag2h', 'lag3h', 'lag4h', 'lag5h', 'lag6h', 'lag1d', 'lag1w', 'lag1a']]

    #if not use_imputed:
    #    y = df[label]
    #    return X, y
    #else:
    #    return X

    y = df[label]
    return X, y


def mean_absolute_percentage_error(y_true, y_pred): 
    """Calculates MAPE given y_true and y_pred"""
    y_true, y_pred = np.array(y_true), np.array(y_pred)
    return np.mean(np.abs((y_true - y_pred) / y_true)) * 100

def remove_numbers_from_string(text):
    """Removes all digits from a string."""
    return re.sub(r"\d+", "", text)

def geh(m,c):
    return np.sqrt((2*(m-c)**2)/(m+c))


rodada_inicio = datetime.datetime.now()

# Define color scheme for plots
color_pal = sns.color_palette()
plt.style.use('fivethirtyeight')

# Define input and output directory
output_dir = r"C:\Users\Camila\TTC Engenharia\ET - Equipe - Documentos\General\ECOR_10_NS_Anchieta\TEC\Tabelas\CSV\Anchieta_SAT10-SAT15"
#output_dir = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\TEC\Tabelas\CSV\SP-160"
filein2016 = os.path.join(output_dir, "2016.csv")
filein2017 = os.path.join(output_dir, "2017.csv")
filein2018 = os.path.join(output_dir, "2018.csv")
filein2022 = os.path.join(output_dir, "2022.csv")
filein2023 = os.path.join(output_dir, "2023.csv")
filein2024 = os.path.join(output_dir, "2024.csv")
fileinFeriados = os.path.join(output_dir, "Feriados.csv")

#DEFINICOES
#----------
ano="2016a2018"
#ano="2022a2024"
imputacao = False  #tenta imputar os dados faltantes para ajudar na previsao
versao = "v4"  #para constar no nome dos arquivos de saida
geh_limite = 20  #qual a diferenca maxima aceitavel na hora vizinha a uma falha, para que se certifique que não há falha parciais nela.
#----------

fileout_csv = os.path.join(output_dir, f"CONTAGEM SAT ECOVIAS {ano}-saida-{versao}.csv")
fileout = os.path.join(output_dir, f"CONTAGEM SAT ECOVIAS {ano}-ESTIMADO-{versao}.xlsx")
fileoutlog = os.path.join(output_dir, f"CONTAGEM SAT ECOVIAS {ano}-ESTIMADO_log-{versao}.txt")

if ano=="2016a2018":
    df2016 = pd.read_csv(filein2016, sep=";", na_values=['-',' '],parse_dates=['DATA'], dayfirst=True)
    df2017 = pd.read_csv(filein2017, sep=";", na_values=['-',' '],parse_dates=['DATA'], dayfirst=True)
    df2018 = pd.read_csv(filein2018, sep=";", na_values=['-',' '],parse_dates=['DATA'], dayfirst=True)
    df = pd.concat([df2016, df2017, df2018], ignore_index=True)
else:
    df2022 = pd.read_csv(filein2022, sep=";", na_values=['-',' '],parse_dates=['DATA'], dayfirst=True)
    df2023 = pd.read_csv(filein2023, sep=";", na_values=['-',' '],parse_dates=['DATA'], dayfirst=True)
    df2024 = pd.read_csv(filein2024, sep=";", na_values=['-',' '],parse_dates=['DATA'], dayfirst=True)
    df = pd.concat([df2022, df2023, df2024], ignore_index=True)

# Load and preprocess data
dfFeriados = pd.read_csv(fileinFeriados, sep=";")
dfFeriados["DATA"] = pd.to_datetime(dfFeriados.DATA.astype(str), format="%d/%m/%Y")

df = df.astype({"DATA": "datetime64[ns]"})

# Create ID field
df["ID"] = df["DESCRICAO"] + "-" + df["NOME_FAIXA"].str[:-1]

# Aggregate data by hour and section
dfhora = df.groupby(["ID", "DATA", "HORÁRIO"]).sum(numeric_only=True).reset_index()
dfhora = dfhora.merge(dfFeriados[["DATA", "FERIADO"]], how="left", left_on="DATA", right_on="DATA")
dfhora["DATAHORA"] = pd.to_datetime(dfhora["DATA"].astype(str) + dfhora["HORÁRIO"].astype(str), format="%Y-%m-%d%H:%M:%S")
dfhora = dfhora.set_index('DATAHORA')

# Debug: Limit to specific ID
#dfhora = dfhora.loc[dfhora["ID"] == "SAT_13 KM 015.030 SUL SP150-SM"]

instructions_data = {
    'Informacoes': [
        'Arquivo criado automaticamente pelo script Sat_v3f.py',
        f'Em {rodada_inicio}',
        f'Processando {dfhora["ID"].unique().size} postos'
    ]
}
df_instrucoes = pd.DataFrame(instructions_data)

vpostos_realizados = []

# Write DataFrames and generate graphs
with pd.ExcelWriter(fileout, engine='openpyxl') as writer:
    df_instrucoes.to_excel(writer, sheet_name="Instrucoes", startrow=0, startcol=0, index=False)

    with open(fileoutlog, "w") as flog:
        flog.write(f"\n===============\nInício do Processamento: {rodada_inicio}\n")
        for posto in dfhora["ID"].unique():
            flog.write(f"\n**************\nProcessing {posto}\n--------------\n")
            print(f"**************\nProcessing {posto}\n--------------")
            df = dfhora.loc[dfhora["ID"] == posto].copy()

            # Handle missing hours
            data_start = str(df.index.year.min())+"-01-01 00:00:00"
            data_end = str(df.index.year.max())+"-12-31 00:00:00"
            data_completa = pd.date_range(start=data_start, end=data_end, freq='h')
            df = df.reindex(data_completa)
            df.loc[df["ID"].isna(),"ID"] = posto

            # Create unique image filenames
            chart_image1 = os.path.join(output_dir, f"chart_train_test_{posto}.png")
            chart_image2 = os.path.join(output_dir, f"chart_hist_{posto}.png")
            chart_image3 = os.path.join(output_dir, f"chart_importance_auto_{posto}.png")
            chart_image4 = os.path.join(output_dir, f"chart_importance_com_{posto}.png")
            chart_image5 = os.path.join(output_dir, f"chart_pred_auto_{posto}.png")
            chart_image6 = os.path.join(output_dir, f"chart_pred_com_{posto}.png")

            # Separate valid and missing data
            #indice_reg_com_problemas = (df["VOLUME_TOTAL"] == 0) | (df["VOLUME_TOTAL"].isna())

            # Separate valid and missing data: Marca registros com zero ou nulo, e os que estao cercados por zero ou nulo
            df["reg_com_problemas"] = False
            df["reg_com_problemas"] = ((df["VOLUME_TOTAL"] == 0) | (df["VOLUME_TOTAL"].isna())) | \
                                      (((df["VOLUME_TOTAL"].shift(1) == 0) | (df["VOLUME_TOTAL"].shift(1).isna())) & \
                                      ((df["VOLUME_TOTAL"].shift(-1) == 0) | (df["VOLUME_TOTAL"].shift(-1).isna())))

            #So os registros que sao vizinho a zero ou nulo serao verificados
            df["reg_com_suspeito_antes_do_nulo"] = (df["reg_com_problemas"]==False) & (df["reg_com_problemas"].shift(-1)==True)
            df["reg_com_suspeito_depois_do_nulo"] = (df["reg_com_problemas"]==False) & (df["reg_com_problemas"].shift(1)==True)
            
            df["VOLUME_TOTAL_anterior"] = df["VOLUME_TOTAL"].shift(1)
            df["VOLUME_TOTAL_posterior"] = df["VOLUME_TOTAL"].shift(-1)

            #Calcula GEH
            df["geh"] = 0
            df.loc[df['reg_com_suspeito_antes_do_nulo']==True, 'geh'] = geh(df.loc[df['reg_com_suspeito_antes_do_nulo']==True, 'VOLUME_TOTAL'], df.loc[df['reg_com_suspeito_antes_do_nulo']==True, 'VOLUME_TOTAL_anterior'])
            df.loc[df['reg_com_suspeito_depois_do_nulo']==True, 'geh'] = geh(df.loc[df['reg_com_suspeito_depois_do_nulo']==True, 'VOLUME_TOTAL'], df.loc[df['reg_com_suspeito_depois_do_nulo']==True, 'VOLUME_TOTAL_posterior'])

            #marca os registros vizinhos aos zero ou nulos com GEH > limite em relacao ao anterior/posterior com numero. Isso e para evitar que a hora vizinha tenha tido falha parcial
            df.loc[df['reg_com_suspeito_antes_do_nulo'], 'reg_com_problemas'] = df.loc[df['reg_com_suspeito_antes_do_nulo'], 'geh'] > geh_limite
            df.loc[df['reg_com_suspeito_depois_do_nulo'], 'reg_com_problemas'] = df.loc[df['reg_com_suspeito_depois_do_nulo'], 'geh'] > geh_limite

            df_missing = df.loc[df["reg_com_problemas"]].copy()
            df_valid = df.loc[~df["reg_com_problemas"]].copy() 
            df_predict = df.copy()


            if imputacao:
                df_predict['VOLUME_AUTO_TOTAL_imputed'] = df_predict['VOLUME_AUTO_TOTAL'].interpolate(method='linear')
                df_predict['VOLUME_COM_TOTAL_imputed'] = df_predict['VOLUME_COM_TOTAL'].interpolate(method='linear')

            num_missing = len(df_missing)
            num_valid = len(df_valid)
            print(f"Missing: {num_missing}, valid: {num_valid}")
            flog.write(f"Missing: {num_missing}, valid: {num_valid}\n")

            if num_missing == 0 or num_valid < num_missing:
                print(f"Skipping {posto} due to insufficient data: missing={num_missing}, valid={num_valid}")
                continue
            else:
                vpostos_realizados.append(posto)

            # Create features on df_valid
            X_Auto, y_Auto = create_features(df_valid, label='VOLUME_AUTO_TOTAL', use_imputed=False)
            X_Com, y_Com = create_features(df_valid, label='VOLUME_COM_TOTAL', use_imputed=False)

            # Split into train and test
            train_size = int(len(df_valid) * 0.8)
            X_Auto_train = X_Auto.iloc[:train_size]
            X_Auto_test = X_Auto.iloc[train_size:]
            y_Auto_train = y_Auto.iloc[:train_size]
            y_Auto_test = y_Auto.iloc[train_size:]

            X_Com_train = X_Com.iloc[:train_size]
            X_Com_test = X_Com.iloc[train_size:]
            y_Com_train = y_Com.iloc[:train_size]
            y_Com_test = y_Com.iloc[train_size:]

            # Plot training and test split
            fig, ax = plt.subplots(figsize=(15, 5))
            df_valid['VOLUME_TOTAL'].iloc[:train_size].plot(ax=ax, label='Training Set', title=f'Data Train/Test Split - {posto}')
            df_valid['VOLUME_TOTAL'].iloc[train_size:].plot(ax=ax, label='Test Set')
            ax.legend(['Training Set', 'Test Set'])
            plt.savefig(chart_image1, bbox_inches='tight')
            plt.close()

            # Plot histogram
            fig, ax = plt.subplots()
            df['VOLUME_TOTAL'].plot(kind='hist', bins=50, ax=ax, title=f'Volume Histogram - {posto}')
            fig.savefig(chart_image2, bbox_inches='tight')
            plt.close()

            # Train model for Autos (preliminary)
            reg = xgb.XGBRegressor(n_estimators=1000, max_depth=6, learning_rate=0.3)
            reg.fit(X_Auto_train, y_Auto_train,
                    eval_set=[(X_Auto_train, y_Auto_train), (X_Auto_test, y_Auto_test)],
                    verbose=0)

            # Evaluate preliminary model
            y_Auto_hat = reg.predict(X_Auto_test)
            rmseAP = mean_squared_error(y_Auto_test, y_Auto_hat)

            # Optimize hyperparameters
            tscv = TimeSeriesSplit(n_splits=5)
            param_grid = {'n_estimators': [100, 500, 1000], 
                          'max_depth': [3, 6, 9], 
                          'learning_rate': [0.01, 0.1, 0.3],
                          'subsample': [0.5, 0.8]}
            #param_grid = {'n_estimators': [500], 'max_depth': [3], 'learning_rate': [0.01, 0.3]}
            grid_search = GridSearchCV(reg, param_grid, cv=tscv, scoring='neg_mean_squared_error')
            grid_search.fit(X_Auto_train, y_Auto_train)
            best_model = grid_search.best_estimator_
            print(f"Hiperparâmetros do melhor modelo Autos: {grid_search.best_params_}")
            flog.write(f"Hiperparâmetros do melhor modelo Autos: {grid_search.best_params_}\n")

            # Train model for Commercials (preliminary)
            regC = xgb.XGBRegressor(n_estimators=1000, max_depth=6, learning_rate=0.3)
            regC.fit(X_Com_train, y_Com_train,
                     eval_set=[(X_Com_train, y_Com_train), (X_Com_test, y_Com_test)],
                     verbose=0)

            # Evaluate preliminary model
            y_Com_hat = regC.predict(X_Com_test)
            rmseCP = mean_squared_error(y_Com_test, y_Com_hat)

            # Optimize hyperparameters
            grid_searchC = GridSearchCV(regC, param_grid, cv=tscv, scoring='neg_mean_squared_error')
            grid_searchC.fit(X_Com_train, y_Com_train)
            best_modelC = grid_searchC.best_estimator_
            print(f"Hiperparâmetros do melhor modelo Comerciais: {grid_searchC.best_params_}")
            flog.write(f"Hiperparâmetros do melhor modelo Comerciais: {grid_searchC.best_params_}\n")

            # Generate predictions
            X_Auto_predict, _ = create_features(df_predict, label='VOLUME_AUTO_TOTAL', use_imputed=imputacao)
            df_predict['VolumeAutos_hat'] = best_model.predict(X_Auto_predict)
            y_Auto_hat = best_model.predict(X_Auto_test)
            rmse = mean_squared_error(y_Auto_test, y_Auto_hat)
            print(f"RMSE Auto preliminar: {rmseAP}")
            print(f"RMSE Auto definitivo: {rmse}")
            flog.write(f"RMSE Auto preliminar: {rmseAP}\n")
            flog.write(f"RMSE Auto definitivo: {rmse}\n")

            X_Com_predict, _ = create_features(df_predict, label='VOLUME_COM_TOTAL', use_imputed=imputacao)
            df_predict['VolumeComerciais_hat'] = best_modelC.predict(X_Com_predict)
            y_Com_hat = best_modelC.predict(X_Com_test)
            rmse = mean_squared_error(y_Com_test, y_Com_hat)
            print(f"RMSE Com preliminar: {rmseCP}")
            print(f"RMSE Com definitivo: {rmse}")
            flog.write(f"RMSE Com preliminar: {rmseCP}\n")
            flog.write(f"RMSE Com definitivo: {rmse}\n")

            # Plot feature importance for Autos
            fig, ax = plt.subplots()
            xgb.plot_importance(best_model, height=0.9, ax=ax, title=f'Feature Importance Autos - {posto}')
            fig.savefig(chart_image3, bbox_inches='tight')
            plt.close()

            # Plot feature importance for Commercials
            fig, ax = plt.subplots()
            xgb.plot_importance(best_modelC, height=0.9, ax=ax, title=f'Feature Importance Commercials - {posto}')
            fig.savefig(chart_image4, bbox_inches='tight')
            plt.close()

            # Plot comparison for Autos
            fig, ax = plt.subplots(figsize=(15, 5))
            df_predict[['VOLUME_AUTO_TOTAL', 'VolumeAutos_hat']].plot(ax=ax, title=f'Autos Prediction - {posto}')
            fig.savefig(chart_image5, bbox_inches='tight')
            plt.close()

            # Plot comparison for Commercials
            fig, ax = plt.subplots(figsize=(15, 5))
            df_predict[['VOLUME_COM_TOTAL', 'VolumeComerciais_hat']].plot(ax=ax, title=f'Commercials Prediction - {posto}')
            fig.savefig(chart_image6, bbox_inches='tight')
            plt.close()

            # Write DataFrame to its sheet
            df_predict.to_excel(writer, sheet_name=posto, startrow=0, startcol=0, index=True)
        flog.write(f"\n==============\nTérmino do Processamento {datetime.datetime.now()}\n")

# Add images to the Excel file
book = load_workbook(fileout)
for posto in vpostos_realizados:
    print(f"Adding images for {posto}")
    ws = book[posto]
    
    chart_image1 = os.path.join(output_dir, f"chart_train_test_{posto}.png")
    chart_image2 = os.path.join(output_dir, f"chart_hist_{posto}.png")
    chart_image3 = os.path.join(output_dir, f"chart_importance_auto_{posto}.png")
    chart_image4 = os.path.join(output_dir, f"chart_importance_com_{posto}.png")
    chart_image5 = os.path.join(output_dir, f"chart_pred_auto_{posto}.png")
    chart_image6 = os.path.join(output_dir, f"chart_pred_com_{posto}.png")

    ws.add_image(Image(chart_image1), 'V1')
    ws.add_image(Image(chart_image2), 'V26')
    ws.add_image(Image(chart_image3), 'V52')
    ws.add_image(Image(chart_image4), 'V78')
    ws.add_image(Image(chart_image5), 'V104')
    ws.add_image(Image(chart_image6), 'V130')

book.save(fileout)
print(f"Excel file '{fileout}' created successfully!")