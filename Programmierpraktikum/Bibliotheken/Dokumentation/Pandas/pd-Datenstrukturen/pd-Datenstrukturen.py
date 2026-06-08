import pandas as pd

buecher_namen_array = [
    "Harry Potter und der Stein der Weisen",
    "Der kleine Prinz",
    "Die unendliche Geschichte"
]

# A1

buecher_namen_series = pd.Series(
    buecher_namen_array,
    index=["3-551-32011-X", "3-7920-0024-5", "3-522-20202-3"]
)

print(buecher_namen_series)

# print(buecher_namen_series[2])

# A2

print(buecher_namen_series["3-522-20202-3"])

buecher_preis_dict = {
    "3-522-20202-3": 12.99,
    "3-551-32011-X": 5.99,
    "3-7920-0024-5": 5.90
}

buecher_preis_series = pd.Series(buecher_preis_dict)

print(buecher_preis_series)

# A3

buecher_bewertung_dict = {
    "3-522-20202-3": 9,
    "3-551-32011-X": 8,
    "3-7920-0024-5": 10
}

buecher_bewertung_series = pd.Series(buecher_bewertung_dict)

print(buecher_bewertung_series)

isbn = "3-522-20202-3"

print(buecher_namen_series[isbn])
print(buecher_preis_series[isbn])
print(buecher_bewertung_series[isbn])

buecher_dict = {
    "Buchname": buecher_namen_series,
    "Preis in €": buecher_preis_series,
    "Bewertung": buecher_bewertung_series
}

buecher_df = pd.DataFrame(buecher_dict)
print(buecher_df)

# A4

kosten_spalte = buecher_df["Preis in €"]

print(kosten_spalte)

# A5

print(buecher_df["Buchname"]["3-522-20202-3"])
