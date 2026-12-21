# Zapisujemy kod do pliku magazyn.py przy użyciu magii Colab

with open('magazyn.py', 'w', encoding='utf-8') as f:
    f.write('''# -*- coding: utf-8 -*-
import pandas as pd
import random

def generuj_towary(seed=42):
    \"\"\"
    Generuje początkową listę 6-8 przykładowych towarów dla magazynu elektroniki.
    Używa generatora z określonym ziarnem (seed) w celu powtarzalności wyników.
    \"\"\"
    generator = random.Random(seed)
    
    # Przykładowe towary dla wariantu magazynu elektroniki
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
        # Losowa liczba sztuk od 5 do 50 na start
        liczba = generator.randint(5, 50)
        dane.append({"nazwa": towar, "liczba": liczba})
        
    # Tworzymy DataFrame z dokładnie wymaganymi kolumnami
    return pd.DataFrame(dane, columns=["nazwa", "liczba"])

def przyjecie(df, nazwa, n):
    \"\"\"
    Przyjmuje towar do magazynu. Zwraca nowy DataFrame (pracuje na kopii).
    \"\"\"
    if n <= 0:
        raise ValueError("Ilość przyjmowanego towaru musi być większa od zera.")
        
    nowy_df = df.copy()
    nazwa_znormalizowana = nazwa.strip()
    
    # Sprawdzamy, czy towar już istnieje w magazynie (ignorurowanie wielkości liter przy wyszukiwaniu)
    maska = nowy_df["nazwa"].str.lower() == nazwa_znormalizowana.lower()
    
    if maska.any():
        # Jeśli towar istnieje, zwiększamy jego ilość
        indeks = nowy_df[maska].index[0]
        obecna_ilosc = nowy_df.loc[indeks, "liczba"]
        nowy_df.loc[indeks, "liczba"] = obecna_ilosc + n
    else:
        # Jeśli towaru nie ma, dopisujemy go za pomocą pd.concat zgodnie z wymaganiami
        nowy_towar = pd.DataFrame([{"nazwa": nazwa_znormalizowana, "liczba": n}])
        nowy_df = pd.concat([nowy_df, nowy_towar], ignore_index=True)
        
    return nowy_df

def wydanie(df, nazwa, n):
    \"\"\"
    Wydaje towar z magazynu. Zwraca nowy DataFrame (pracuje na kopii).
    Zgłasza ValueError, jeśli towaru nie ma lub stan jest niewystarczający.
    \"\"\"
    if n <= 0:
        raise ValueError("Ilość wydawanego towaru musi być większa od zera.")
        
    nowy_df = df.copy()
    nazwa_znormalizowana = nazwa.strip()
    
    maska = nowy_df["nazwa"].str.lower() == nazwa_znormalizowana.lower()
    
    if not maska.any():
        raise ValueError(f"Błąd: Towar \"{nazwa_znormalizowana}\" nie istnieje w magazynie.")
        
    indeks = nowy_df[maska].index[0]
    obecny_stan = nowy_df.loc[indeks, "liczba"]
    
    if obecny_stan < n:
        raise ValueError(
            f"Błąd: Niewystarczająca ilość towaru \"{nazwa_znormalizowana}\". "
            f"Dostępne: {obecny_stan} szt., próba wydania: {n} szt."
        )
        
    # Zmniejszenie stanu magazynowego (towar zostaje w tabeli nawet przy stanie 0)
    nowy_df.loc[indeks, "liczba"] = obecny_stan - n
    return nowy_df
''')
print("Plik magazyn.py został pomyślnie utworzony.")
