import pandas as pd

erststimmen_df = pd.read_csv(
    "Berlin_BT25_W1.csv",
    sep=";",
    encoding="latin1"
)

# A1

print(erststimmen_df.head(15))

# A2

print(erststimmen_df.sample(5))

# A3

print(erststimmen_df.sample(frac=1/3))

# Für Antworten der Markdown Fragen:

# print(erststimmen_df.info())

# print(erststimmen_df.describe())

# print(erststimmen_df.describe()["SPD"]["max"])

# print(erststimmen_df.describe()["CDU"]["min"])

# print(erststimmen_df.describe()["CDU"]["min"])

# print(erststimmen_df.describe()["FDP"]["mean"])
