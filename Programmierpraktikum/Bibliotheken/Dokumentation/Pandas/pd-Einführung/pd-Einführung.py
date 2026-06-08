import pandas as pd

erststimmen_datensatz = pd.read_csv(
    "Berlin_BT25_W1.csv",
    sep=";",
    encoding="latin1"
)

print(erststimmen_datensatz.shape)