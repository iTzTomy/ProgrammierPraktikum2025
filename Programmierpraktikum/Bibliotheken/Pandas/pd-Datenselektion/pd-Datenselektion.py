import pandas as pd

erststimmen_df = pd.read_csv(
    "Berlin_BT25_W1.csv",
    sep=";",
    encoding="latin1"
)

# A1

auswahl = erststimmen_df[["Wahlbezirk", "Gültige Stimmen", "CDU"]]

print(auswahl)

# A2

print(erststimmen_df[0:10])

# A3

print(erststimmen_df[0:50:3])

# A4

print(erststimmen_df[["Wahlbezirk", "Gültige Stimmen"]][5:6]) # Da Slicing das Ende nicht einschließt, muss [5:6] verwendet werden

# A5

print(erststimmen_df[5:6][["Wahlbezirk", "Gültige Stimmen"]])

# A6

print(erststimmen_df.at[0, "CDU"])

# A7

print(erststimmen_df.loc[0, "CDU"])

# A8

print(erststimmen_df.loc[[0, 2], ["CDU", "Gültige Stimmen"]])

# A9

print(erststimmen_df.loc[:4, "Adresse":"Wahlbezirk"])

# A10

print(erststimmen_df.iat[0, 0])

# A11

print(erststimmen_df.iloc[10:51, 1:5])  # loc schließt den Endwert ein, iloc nicht
