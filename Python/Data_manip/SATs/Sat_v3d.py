#https://www-analyticsvidhya-com.translate.goog/blog/2016/03/complete-guide-parameter-tuning-xgboost-with-codes-python/?_x_tr_sl=en&_x_tr_tl=pt&_x_tr_hl=pt&_x_tr_pto=tc#h-what-are-xgboost-nbsp-parameters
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

warnings.filterwarnings('ignore')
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

    X = df[['hour', 'dayofweek', 'quarter', 'month', 'year',
            'dayofyear', 'dayofmonth', 'weekofyear', 'FERIADO', 'lag1h', 'lag2h', 'lag3h', 'lag4h', 'lag5h', 'lag6h', 'lag1d', 'lag1w', 'lag1a']]
    if label:
        y = df[label]
        return X, y
    return X

def mean_absolute_percentage_error(y_true, y_pred): 
    """Calculates MAPE given y_true and y_pred"""
    y_true, y_pred = np.array(y_true), np.array(y_pred)
    return np.mean(np.abs((y_true - y_pred) / y_true)) * 100

def remove_numbers_from_string(text):
    """Removes all digits from a string.
    Args:
      text: The string to remove numbers from.
    Returns:
      The string with all digits removed.
    """
    return re.sub(r"\d+", "", text)
 

rodada_inicio = datetime.datetime.now()

# Define color scheme for plots
color_pal = sns.color_palette()
plt.style.use('fivethirtyeight')

# Define input and output directory
output_dir = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930"
#define input files
filein2022 = os.path.join(output_dir, "CONTAGEM SAT ECOVIAS 2022.csv")
filein2023 = os.path.join(output_dir, "CONTAGEM SAT ECOVIAS 2023.csv")
filein2024 = os.path.join(output_dir, "CONTAGEM SAT ECOVIAS 2024.csv")
fileinFeriados = os.path.join(output_dir, "Feriados.csv")
#filein2022 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\CONTAGEM SAT ECOVIAS 2022.csv"
#filein2023 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\CONTAGEM SAT ECOVIAS 2023.csv"
#fileinFeriados = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\Feriados.csv"
# Define output file
fileout_csv = os.path.join(output_dir, "CONTAGEM SAT ECOVIAS 2022a2024-saida.csv")
fileout = os.path.join(output_dir, "CONTAGEM SAT ECOVIAS 2022a2024-ESTIMADO.xlsx")
fileoutlog = os.path.join(output_dir, "CONTAGEM SAT ECOVIAS 2022a2024-ESTIMADO_log.txt")
#fileout = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\CONTAGEM SAT ECOVIAS 2023-ESTIMADO_2.xlsx"

# Load and preprocess data
df2022 = pd.read_csv(filein2022, sep=";")
df2023 = pd.read_csv(filein2023, sep=";")
df2024 = pd.read_csv(filein2024, sep=";")
dfFeriados = pd.read_csv(fileinFeriados, sep=";")
dfFeriados["DATA"] = pd.to_datetime(dfFeriados.DATA.astype(str), format="%d/%m/%Y")

df = pd.concat([df2022, df2023, df2024], ignore_index=True)
df = df.astype({"DATA": "datetime64[ns]"})

#cria campo ID sendo a somatoria do posto e do laco sem o numero da faixa
df["ID"] = df["DESCRICAO"] + "-" + df["NOME_FAIXA"].str[:-1]

# Aggregate data by hour and section
dfhora = df.groupby(["ID", "DATA", "HORÁRIO"]).sum(numeric_only=True).reset_index()
dfhora = dfhora.merge(dfFeriados[["DATA", "FERIADO"]], how="left", left_on="DATA", right_on="DATA")
dfhora["DATAHORA"] = pd.to_datetime(dfhora["DATA"].astype(str) + dfhora["HORÁRIO"].astype(str), format="%Y-%m-%d%H:%M:%S")
dfhora = dfhora.set_index('DATAHORA')

#*********** Somente para debug
dfhora = dfhora.loc[dfhora["ID"] == "SAT_13-SM"]
#***********
# depois testar com completar horas faltantes
# depois testar com 0=NAN

instructions_data = {
    'Informacoes': [
        'Arquivo criado automaticamente pelo script Sat_v3d.py',
        f'Em {rodada_inicio}',
        f'Processando {dfhora["ID"].unique().size} postos'
    ]
}
df_instrucoes = pd.DataFrame(instructions_data)

vpostos_realizados = []

# Step 1: Write all DataFrames and generate unique graphs
with pd.ExcelWriter(fileout, engine='openpyxl') as writer:
    df_instrucoes.to_excel(writer, sheet_name="Instrucoes", startrow=0, startcol=0, index=False)

    with open(fileoutlog, "w") as flog:
        flog.write(f"\n===============\nInício do Processamento: {rodada_inicio}\n")
        for posto in dfhora["ID"].unique():
            flog.write(f"\n**************\nProcessing {posto}\n--------------\n")
            print(f"**************\nProcessing {posto}\n--------------")
            df = dfhora.loc[dfhora["ID"] == posto].copy()

            #Adicionar eventuais registros de horas faltantes   
            data_start = str(df.index.year.min())+"-01-01 00:00:00"
            data_end = str(df.index.year.max())+"-12-31 00:00:00"
            data_completa = pd.date_range(start=data_start, 
                                        end=data_end, 
                                        freq='h')
            df = df.reindex(data_completa)
            df.loc[df["ID"].isna(),"ID"] = posto

            #print(df.head(160))
            #df.to_csv(os.path.join(output_dir, f"{posto}-DDD.csv"))

            # Create unique image filenames for this posto
            chart_image1 = os.path.join(output_dir, f"chart_train_test_{posto}.png")
            chart_image2 = os.path.join(output_dir, f"chart_hist_{posto}.png")
            chart_image3 = os.path.join(output_dir, f"chart_importance_auto_{posto}.png")
            chart_image4 = os.path.join(output_dir, f"chart_importance_com_{posto}.png")
            chart_image5 = os.path.join(output_dir, f"chart_pred_auto_{posto}.png")
            chart_image6 = os.path.join(output_dir, f"chart_pred_com_{posto}.png")

            # Create train and test DataFrames
            indice_reg_com_problemas = (df["VOLUME"] == 0) | (df["VOLUME"].isna())
            df_missing = df.loc[indice_reg_com_problemas].copy()
            df_valid = df.loc[~indice_reg_com_problemas].copy()
            df_predict = df.copy()

            num_missing = len(df_missing)
            num_valid = len(df_valid)

            print(f"Missing: {num_missing}, valid: {num_valid}")
            flog.write(f"Missing: {num_missing}, valid: {num_valid}\n")

            if num_missing == 0 or num_valid < num_missing:
                # se não tem dados suficientes ou não tiver dados faltantes, pular para o próximo posto
                print(f"Skipping {posto} due to insufficient data: missing={num_missing}, valid={num_valid}")
                continue
            else:
                vpostos_realizados.append(posto)

            train_size = int(len(df_valid) * 0.8)
            df_train = df_valid.iloc[:train_size]
            df_test = df_valid.iloc[train_size:]

            #Deixa os NAN pra ver o que acontece.
            #train_size = int(len(df) * 0.8)
            #df_train = df.iloc[:train_size]
            #df_test = df.iloc[train_size:]

            # Plot training and test split
            fig, ax = plt.subplots(figsize=(15, 5))
            df_train["VOLUME"].plot(ax=ax, label='Training Set', title=f'Data Train/Test Split - {posto}')
            df_test["VOLUME"].plot(ax=ax, label='Test Set')
            ax.legend(['Training Set', 'Test Set'])
            plt.savefig(chart_image1, bbox_inches='tight')
            plt.close()

            # Plot histogram
            fig, ax = plt.subplots()
            df['VOLUME'].plot(kind='hist', bins=50, ax=ax, title=f'Volume Histogram - {posto}')
            fig.savefig(chart_image2, bbox_inches='tight')
            plt.close()

            # Create time series features
            X_Auto_train, y_Auto_train = create_features(df_train, label='VOLUME_AUTO')
            X_Auto_test, y_Auto_test = create_features(df_test, label='VOLUME_AUTO')
            X_Auto_predict, y_Auto_predict = create_features(df_predict, label='VOLUME_AUTO')

            X_Com_train, y_Com_train = create_features(df_train, label='VOLUME_COMERCIAL')
            X_Com_test, y_Com_test = create_features(df_test, label='VOLUME_COMERCIAL')
            X_Com_predict, y_Com_predict = create_features(df_predict, label='VOLUME_COMERCIAL')

            # Train model for Autos (modelo preliminar)
            reg = xgb.XGBRegressor(n_estimators=1000, max_depth=6, learning_rate=0.3)
            reg.fit(X_Auto_train, y_Auto_train,
                    eval_set=[(X_Auto_train, y_Auto_train), (X_Auto_test, y_Auto_test)],
                    verbose=0)

            #avaliar o desempenho do modelo preliminar
            y_Auto_hat = reg.predict(X_Auto_test)
            rmseAP = mean_squared_error(y_Auto_test, y_Auto_hat)

            #Otimizar hiperparametros
            tscv = TimeSeriesSplit(n_splits=5)
            param_grid = {'n_estimators': [50, 200, 500, 1000], 'max_depth': [3, 6, 9], 'learning_rate': [0.01, 0.1, 0.3]}
            grid_search = GridSearchCV(reg, param_grid, cv=tscv, scoring='neg_mean_squared_error')
            grid_search.fit(X_Auto_train, y_Auto_train)
            best_model = grid_search.best_estimator_
            print(" Hiperparâmetros do melhor modelo Autos:", grid_search.best_params_)
            flog.write(f" Hiperparâmetros do melhor modelo Autos: {grid_search.best_params_}\n")

            # Train model for Commercials (modelo preliminar)
            regC = xgb.XGBRegressor(n_estimators=1000, max_depth=6, learning_rate=0.3)
            regC.fit(X_Com_train, y_Com_train,
                    eval_set=[(X_Com_train, y_Com_train), (X_Com_test, y_Com_test)],
                    verbose=0)

            #avaliar o desempenho do modelo preliminar
            y_Com_hat = regC.predict(X_Com_test)
            rmseCP = mean_squared_error(y_Com_test, y_Com_hat)

            #Otimizar hiperparametros
            #tscv = TimeSeriesSplit(n_splits=5)
            #param_grid = {'n_estimators': [50, 100, 200], 'max_depth': [3, 5, 7], 'learning_rate': [0.01, 0.1, 0.3]}
            grid_searchC = GridSearchCV(regC, param_grid, cv=tscv, scoring='neg_mean_squared_error')
            grid_searchC.fit(X_Com_train, y_Com_train)
            best_modelC = grid_searchC.best_estimator_
            print(" Hiperparâmetros do melhor modelo Comerciais:", grid_searchC.best_params_)
            flog.write(f" Hiperparâmetros do melhor modelo Comerciais: {grid_searchC.best_params_}\n")

            # Generate predictions
            df_train['VolumeAutos_hat'] = best_model.predict(X_Auto_train)
            df_test['VolumeAutos_hat'] = best_model.predict(X_Auto_test)
            df_predict['VolumeAutos_hat'] = best_model.predict(X_Auto_predict)
            rmse = mean_squared_error(y_Auto_test, df_test['VolumeAutos_hat'])
            print(f"RMSE Auto preliminar: {rmseAP}")
            print(f"RMSE Auto definitivo: {rmse}")
            flog.write(f"RMSE Auto preliminar: {rmseAP}\n")
            flog.write(f"RMSE Auto definitivo: {rmse}\n")


            df_train['VolumeComerciais_hat'] = best_modelC.predict(X_Com_train)
            df_test['VolumeComerciais_hat'] = best_modelC.predict(X_Com_test)
            df_predict['VolumeComerciais_hat'] = best_modelC.predict(X_Com_predict)
            rmse = mean_squared_error(y_Com_test, df_test['VolumeComerciais_hat'])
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
            df_predict[['VOLUME_AUTO', 'VolumeAutos_hat']].plot(ax=ax, title=f'Autos Prediction - {posto}')
            fig.savefig(chart_image5, bbox_inches='tight')
            plt.close()

            # Plot comparison for Commercials
            fig, ax = plt.subplots(figsize=(15, 5))
            df_predict[['VOLUME_COMERCIAL', 'VolumeComerciais_hat']].plot(ax=ax, title=f'Commercials Prediction - {posto}')
            fig.savefig(chart_image6, bbox_inches='tight')
            plt.close()

            # Write DataFrame to its sheet
            df_predict.to_excel(writer, sheet_name=posto, startrow=0, startcol=0, index=True)
        flog.write(f"\n==============\nTérmino do Processamento {datetime.datetime.now()}\n")


# Step 2: Add images to the Excel file
book = load_workbook(fileout)
for posto in vpostos_realizados:
    print(f"Adding images for {posto}")
    ws = book[posto]
    
    # Define image paths for this posto
    chart_image1 = os.path.join(output_dir, f"chart_train_test_{posto}.png")
    chart_image2 = os.path.join(output_dir, f"chart_hist_{posto}.png")
    chart_image3 = os.path.join(output_dir, f"chart_importance_auto_{posto}.png")
    chart_image4 = os.path.join(output_dir, f"chart_importance_com_{posto}.png")
    chart_image5 = os.path.join(output_dir, f"chart_pred_auto_{posto}.png")
    chart_image6 = os.path.join(output_dir, f"chart_pred_com_{posto}.png")

    # Add images at specified locations
    ws.add_image(Image(chart_image1), 'V1')
    ws.add_image(Image(chart_image2), 'V26')
    ws.add_image(Image(chart_image3), 'V52')
    ws.add_image(Image(chart_image4), 'V78')
    ws.add_image(Image(chart_image5), 'V104')
    ws.add_image(Image(chart_image6), 'V130')

# Save the workbook with all images
book.save(fileout)
print(f"Excel file '{fileout}' created successfully!")
