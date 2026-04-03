import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import xgboost as xgb
from sklearn.metrics import mean_squared_error
from openpyxl import load_workbook
from openpyxl.drawing.image import Image
import os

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

# Define color scheme for plots
color_pal = sns.color_palette()
plt.style.use('fivethirtyeight')

# Define input files
filein2022 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\CONTAGEM SAT ECOVIAS 2022.csv"
filein2023 = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\CONTAGEM SAT ECOVIAS 2023.csv"
fileinFeriados = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\Feriados.csv"

# Define output file
fileout = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\CONTAGEM SAT ECOVIAS 2023-ESTIMADO_2.xlsx"
output_dir = r"D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930"

# Load and preprocess data
df2022 = pd.read_csv(filein2022, sep=";")
df2023 = pd.read_csv(filein2023, sep=";")
dfFeriados = pd.read_csv(fileinFeriados, sep=";")
dfFeriados["DATA"] = pd.to_datetime(dfFeriados.DATA.astype(str), format="%d/%m/%Y")

df = pd.concat([df2022, df2023], ignore_index=True)
df = df.astype({"DATA": "datetime64[ns]"})

# Aggregate data by hour and section
dfhora = df.groupby(["DESCRICAO", "DATA", "HORÁRIO"]).sum(numeric_only=True).reset_index()
dfhora = dfhora.merge(dfFeriados[["DATA", "FERIADO"]], how="left", left_on="DATA", right_on="DATA")
dfhora["DATAHORA"] = pd.to_datetime(dfhora["DATA"].astype(str) + dfhora["HORÁRIO"].astype(str), format="%Y-%m-%d%H:%M:%S")
dfhora = dfhora.set_index('DATAHORA')

vpostos_realizados = []

# Step 1: Write all DataFrames and generate unique graphs
with pd.ExcelWriter(fileout, engine='openpyxl') as writer:
    for posto in dfhora["DESCRICAO"].unique():
        print(f"Processing {posto}")
        df = dfhora.loc[dfhora["DESCRICAO"] == posto].copy()

        # Create unique image filenames for this posto
        chart_image1 = os.path.join(output_dir, f"chart_train_test_{posto}.png")
        chart_image2 = os.path.join(output_dir, f"chart_hist_{posto}.png")
        chart_image3 = os.path.join(output_dir, f"chart_importance_auto_{posto}.png")
        chart_image4 = os.path.join(output_dir, f"chart_importance_com_{posto}.png")
        chart_image5 = os.path.join(output_dir, f"chart_pred_auto_{posto}.png")
        chart_image6 = os.path.join(output_dir, f"chart_pred_com_{posto}.png")

        # Create train and test DataFrames
        df_train = df.loc[df["VOLUME"] != 0].copy()
        df_test = df.loc[df["VOLUME"] == 0].copy()
        df_predict = df.copy()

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

        if len(X_Auto_train) == 0 or len(X_Com_train) == 0 or len(X_Auto_test) == 0 or len(X_Com_test) == 0:
            continue
        else:
            vpostos_realizados.append(posto)

        #print(X_Auto_train.shape)
        #print(y_Auto_train.shape)
        #print(X_Auto_test.shape)
        #print(y_Auto_test.shape)

        # Train model for Autos
        reg = xgb.XGBRegressor(n_estimators=1000)
        reg.fit(X_Auto_train, y_Auto_train,
                eval_set=[(X_Auto_train, y_Auto_train), (X_Auto_test, y_Auto_test)],
                verbose=100)

        # Plot feature importance for Autos
        fig, ax = plt.subplots()
        xgb.plot_importance(reg, height=0.9, ax=ax, title=f'Feature Importance Autos - {posto}')
        fig.savefig(chart_image3, bbox_inches='tight')
        plt.close()

        # Train model for Commercials
        regC = xgb.XGBRegressor(n_estimators=1000)
        regC.fit(X_Com_train, y_Com_train,
                 eval_set=[(X_Com_train, y_Com_train), (X_Com_test, y_Com_test)],
                 verbose=100)

        # Plot feature importance for Commercials
        fig, ax = plt.subplots()
        xgb.plot_importance(regC, height=0.9, ax=ax, title=f'Feature Importance Commercials - {posto}')
        fig.savefig(chart_image4, bbox_inches='tight')
        plt.close()

        # Generate predictions
        df_train['VolumeAutos_hat'] = reg.predict(X_Auto_train)
        df_test['VolumeAutos_hat'] = reg.predict(X_Auto_test)
        df_predict['VolumeAutos_hat'] = reg.predict(X_Auto_predict)

        df_train['VolumeComerciais_hat'] = regC.predict(X_Com_train)
        df_test['VolumeComerciais_hat'] = regC.predict(X_Com_test)
        df_predict['VolumeComerciais_hat'] = regC.predict(X_Com_predict)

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