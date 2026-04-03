import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
import itertools

def transform_dataframe(df):
    # Create a copy of the original DataFrame to avoid modifying it directly
    transformed_df = df.copy()

    transformed_df['P2P3A'] = (transformed_df['P2A']+transformed_df['P2A'])/2
    transformed_df['P2P3C'] = (transformed_df['P2C']+transformed_df['P2C'])/2

    colunas = transformed_df.columns
    for col in colunas:
        # Log transformation
        transformed_df[f'{col}_log'] = np.log(transformed_df[col])
        
        # Percentual variance with the row above
        transformed_df[f'{col}_percentual_variance'] = transformed_df[col].pct_change()
        
        # Difference in log (dlog)
        transformed_df[f'{col}_dlog'] = transformed_df[f'{col}_log'].diff()
    
    return transformed_df

#Recorte temporal:
initial_date = pd.to_datetime('01/01/2010', dayfirst=True)
final_date = pd.to_datetime('31/12/2024', dayfirst=True)

transf_suffix = ['', '_log','_percentual_variance','_dlog']

# Load the CSV file into a Pandas DataFrame
file_path = 'your_file.csv'  # Replace with the path to your CSV file
df = pd.read_csv(r"D:\DATA\TTC Engenharia\ET - Equipe - General\GEPR_02_ET_CONCER\TEC\Projecoes\Regional\DadosCONCER_anuais.csv", delimiter=";", parse_dates=['DATE'], dayfirst=True)

# Convert the DATE column to datetime and set it as the index
#df['DATE'] = pd.to_datetime(df['DATE'])
df.set_index('DATE', inplace=True)

#filtra df no intervalo de datas fornecido
#df = df[(df['DATE'] >= initial_date) & (df['DATE'] <= final_date)]
df = df.loc[initial_date:final_date]

# Define the explanatory variables (X) and the target variable (Y)
X_columns_orig = ['PIBBR', 'PIBRJ']
Y_columns_orig = ['P1A','P2A','P3A','P2P3A','P1C','P2C','P3C','P2P3C']

df = transform_dataframe(df)

print(df.head(20))

for suffix in transf_suffix:
    X_columns = [word + suffix for word in X_columns_orig]
    Y_columns = [word + suffix for word in Y_columns_orig]

    if suffix == '_percentual_variance':
        df = df.iloc[1:]   #elimina primeira linha = ***PERIGO*** Linha nada generica que pode dar merda

    for Y_column in Y_columns:
        print("******** Variable: ", Y_column)
        # Split the data into training and testing sets
        X = df[X_columns]
        y = df[Y_column]
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # Initialize variables to store the best model and its performance
        best_r2 = -np.inf
        best_combination = None
        best_model = None

        # Generate all possible combinations of explanatory variables
        for r in range(1, len(X_columns) + 1):
            for combination in itertools.combinations(X_columns, r):

                # Select the current combination of columns
                X_train_subset = X_train[list(combination)]
                X_test_subset = X_test[list(combination)]

                # Fit the linear regression model
                model = LinearRegression()
                model.fit(X_train_subset, y_train)

                # Predict on the test set
                y_pred = model.predict(X_test_subset)

                # Calculate the R-squared value
                r2 = r2_score(y_test, y_pred)
                #compute adjusted R-squared
                r2adj = 1 - ( 1-r2 ) * ( len(y) - 1 ) / ( len(y) - X.shape[1] - 1 )

                print("Combination:", combination, "R-squared:", r2, "Adjusted R-squared:", r2adj)

                # Update the best model if the current one is better
                if r2 > best_r2:
                    best_r2 = r2
                    best_combination = combination
                    best_model = model

        # Output the best combination and its R-squared value
        print(f"Best combination of variables: {best_combination}")
        print(f"Best R-squared value: {best_r2}")

        # Print the coefficients of the best model
        print("Coefficients of the best model:")
        for feature, coef in zip(best_combination, best_model.coef_):
            print(f"{feature}: {coef}")
        print(f"Intercept: {best_model.intercept_}")

        # Optional: Save the best model to a file (e.g., using joblib or pickle)
        # import joblib
        # joblib.dump(best_model, 'best_linear_regression_model.pkl')
