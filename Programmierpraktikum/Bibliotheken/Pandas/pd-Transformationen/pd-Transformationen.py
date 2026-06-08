import pandas as pd

erststimmen_df = pd.read_csv(
    "Berlin_BT25_W1.csv",
    sep=";",
    encoding="latin1"
)

# A1

erststimmen_df["SPD_pro_Waehlende"] = erststimmen_df["SPD"] / erststimmen_df["Wählende"]

# A2

erststimmen_df["Bezirksname_Laenge"] = erststimmen_df["Bezirksname"].apply(len)

# A3

def verdopple_ungerade(stimmen):
    if stimmen % 2 != 0:
        return stimmen * 2
    return stimmen

erststimmen_df["SPD"] = erststimmen_df["SPD"].apply(verdopple_ungerade)

# A4

erststimmen_df["SPD"] = erststimmen_df["SPD"].apply(lambda stimmen: stimmen * 2 if stimmen % 2 != 0 else stimmen)

# A5

bezirke_dict = {
    "Mitte": "MI",
    "Charlottenburg-Wilmersdorf": "CW",
    "Friedrichshain-Kreuzberg": "FK",
    "Pankow": "PA",
    "Spandau": "SP",
    "Steglitz-Zehlendorf": "SZ",
    "Tempelhof-Schöneberg": "TS",
    "Neukölln": "NE",
    "Treptow-Köpenick": "TK",
    "Marzahn-Hellersdorf": "MH",
    "Lichtenberg": "LI",
    "Reinickendorf": "RE"
}

# A5

erststimmen_df["Bezirksname"] = erststimmen_df["Bezirksname"].apply(lambda x: bezirke_dict[x]) # mit apply()

# A6

erststimmen_df["Bezirksname"] = erststimmen_df["Bezirksname"].map(bezirke_dict) # mit map()
