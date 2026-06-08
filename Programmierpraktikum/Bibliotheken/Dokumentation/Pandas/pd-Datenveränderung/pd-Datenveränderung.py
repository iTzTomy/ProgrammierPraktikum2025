import pandas as pd

erststimmen_df = pd.read_csv(
    "Berlin_BT25_W1.csv",
    sep=";",
    encoding="latin1"
)

# A1

erststimmen_df.loc[:, "Stimmart"] = "Bearbeitet"  # gesamte Spalte auf "Bearbeitet" setzen

# A2

erststimmen_df.loc[0, "Bezirksname"] = "Mitte Neu"

# A3

erststimmen_df.loc[erststimmen_df["Bezirksname"] == "Mitte", "Bezirksnummer"] = 999

# A4

df = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})

subset = df["a"].copy()  # explizit eine unabhängige Kopie erzeugen
subset[0] = 999

# A5

erststimmen_df.loc[(erststimmen_df["Wählende"] > 500) & (erststimmen_df["Gültige Stimmen"] > 400), "SPD"] = -999

# A6

pd.options.mode.copy_on_write = True  # Copy-on-Write aktivieren



