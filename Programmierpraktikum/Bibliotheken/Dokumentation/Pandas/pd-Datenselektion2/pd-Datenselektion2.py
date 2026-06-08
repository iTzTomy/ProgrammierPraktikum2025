import pandas as pd

erststimmen_df = pd.read_csv(
    "Berlin_BT25_W1.csv",
    sep=";",
    encoding="latin1"
)

# print(erststimmen_df["Die Linke"] < 10)

# A1

print((erststimmen_df["Die Linke"] > 20).sum())  # trifft 3565 Zeilen

# A2

print((erststimmen_df["Die Linke"] == 27).sum())  # trifft 11 Zeilen

# A3

print((erststimmen_df["Die Linke"] > erststimmen_df["CDU"]).sum())  # trifft 1787 Zeilen

# A4

print(((erststimmen_df["Die Linke"] >= 10) & (erststimmen_df["Die Linke"] <= 99)).sum())  # trifft 1792 Zeilen

# A5

print(((erststimmen_df["Die Linke"] > 50) & (erststimmen_df["Gültige Stimmen"] < 250)).sum())  # trifft 5 Zeilen

# A6

print(erststimmen_df[erststimmen_df["Bezirksname"] != "Mitte"])  # alle Wahlbezirke außer Mitte

# A7

print(erststimmen_df[(erststimmen_df["Die Linke"] > erststimmen_df["CDU"]) & (erststimmen_df["Die Linke"] < erststimmen_df["SPD"])])  # Die Linke > CDU und Die Linke < SPD

# A8

print(erststimmen_df.loc[(erststimmen_df["Die Linke"] > erststimmen_df["CDU"]) & (erststimmen_df["Die Linke"] < erststimmen_df["SPD"])])  # Die Linke > CDU und Die Linke < SPD

# A9

print(erststimmen_df.query('Bezirksname != "Mitte"'))  # alle Wahlbezirke außer Mitte

# A10

print(erststimmen_df.query("`Die Linke` > CDU and `Die Linke` < SPD"))  # Die Linke > CDU und Die Linke < SPD

# A11

print(erststimmen_df.filter(like="1", axis=0))  # axis=0 filtert Zeilen, deren Index eine "1" enthält

# A12

print(erststimmen_df.filter(regex="(?i)bezirk", axis=1))  # axis=1 filtert Spalten, die "bezirk" im Namen enthalten

# A13

print(erststimmen_df.sort_values(by="Bezirksname", ascending=False))  # nach Bezirksname absteigend sortieren

# A14

print(erststimmen_df[erststimmen_df["CDU"] > erststimmen_df["SPD"]].sort_values(by="SPD", ascending=False))  # CDU > SPD, nach SPD absteigend sortiert
