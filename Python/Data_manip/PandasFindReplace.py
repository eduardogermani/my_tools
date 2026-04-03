import pandas as pd
fi = "D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\CONTAGEM SAT ECOVIAS 2024.csv"
fo = "D:\DATA\TTC Engenharia\ET - Equipe - General\ECOR_10_NS_Anchieta\LEV_DADOS\Dados ECO 2024\Recebido240930\CONTAGEM SAT ECOVIAS 2024v1.csv"

corresp={   "SAT_10":"SAT_10 KM 012.040 SUL SP150",
            "SAT_11":"SAT_11 KM 012.040 NORTE SP150",
            "SAT_12":"SAT_12 KM 015.030 NORTE SP150",
            "SAT_13":"SAT_13 KM 015.030 SUL SP150",
            "SAT_14":"SAT_14 KM 017.800 NORTE SP150",
            "SAT_15":"SAT_15 KM 017.800 SUL SP150",
            "SAT_16":"SAT_16 KM 019.250 NORTE SP150",
            "SAT_17":"SAT_17 KM 019.250 CENTRAL SP150",
            "SAT_18":"SAT_18 KM 022.100 NORTE SP150",
            "SAT_20":"SAT_20 KM 025.450 SUL SP150",
            "SAT_21":"SAT_21 KM 029.300 SUL SP150"}

df = pd.read_csv(fi, sep=";")
df["DESCRICAO"] = df["DESCRICAO"].map(corresp)
df.to_csv(fo, index=False, sep=";")


