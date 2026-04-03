#https://stackoverflow.com/questions/44234682/how-to-use-sklearn-when-target-variable-is-a-proportion

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

class LogitRegression(LinearRegression):

    def fit(self, x, p):
        p = np.asarray(p)
        y = np.log(p / (1 - p))
        return super().fit(x, y)

    def predict(self, x):
        y = super().predict(x)
        return 1 / (np.exp(-y) + 1)


if __name__ == '__main__':
    # generate example data
    np.random.seed(42)
    n = 100
    x = np.random.randn(n).reshape(-1, 1)
    noise = 0.1 * np.random.randn(n).reshape(-1, 1)

    db = pd.read_csv(r"D:\DATA\TTC Engenharia\ET - Equipe - General\SOCI_02\ModeloMigracao\stata.csv",header=0)
    print(db.head())
    '''
    p = np.tanh(x + noise) / 2 + 0.5

    model = LogitRegression()
    model.fit(x, p)

    print(model.predict([[-10], [0.0], [1]]))'''