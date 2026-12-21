import pandas as pd
import random

def generuj_towary(seed=42):
    generator = random.Random(seed)
    nazwy_towarow = [
        "Smartfon X1",
        "Laptop Air 13",
        "Słuchawki Bezprzewodowe",
        "Powerbank 20000mAh",
        "Klawiatura Mechaniczna",
        "Mysz Bezprzewodowa",
        "Monitor 27 Cali"
    ]
    dane = []
    for towar in nazwy_towarow:
        liczba = generator.randint(5, 50)
        dane.append({"nazwa": towar, "liczba": liczba})
    return pd.DataFrame(dane, columns=["nazwa", "liczba"])

def przyjecie(df, nazwa, n):
    if n <= 0:
        raise ValueError("Ilość przyjmowanego towaru musi być większa od zera.")
    nowy_df = df.copy()
    nazwa_znormalizowana = nazwa.strip()
    maska = nowy_df["nazwa"].str.lower() == nazwa_znormalizowana.lower()
    if maska.any():
        indeks = nowy_df[maska].index[0]
        obecna_ilosc = nowy_df.loc[indeks, "liczba"]
        nowy_df.loc[indeks, "liczba"] = obecna_ilosc + n
    else:
        nowy_towar = pd.DataFrame([{"nazwa": nazwa_znormalizowana, "liczba": n}])
        nowy_df = pd.concat([nowy_df, nowy_towar], ignore_index=True)
    return nowy_df

def wydanie(df, nazwa, n):
    if n <= 0:
        raise ValueError("Ilość wydawanego towaru musi być większa od zera.")
    nowy_df = df.copy()
    nazwa_znormalizowana = nazwa.strip()
    maska = nowy_df["nazwa"].str.lower() == nazwa_znormalizowana.lower()
    if not maska.any():
        raise ValueError(f"Błąd: Towar '{nazwa_znormalizowana}' nie istnieje w magazynie.")
    indeks = nowy_df[maska].index[0]
    obecny_stan = nowy_df.loc[indeks, "liczba"]
    if obecny_stan < n:
        raise ValueError(f"Błąd: Niewystarczająca ilość towaru '{nazwa_znormalizowana}'. Dostępne: {obecny_stan} szt., próba wydania: {n} szt.")
    nowy_df.loc[indeks, "liczba"] = obecny_stan - n
    return nowy_df
"""
