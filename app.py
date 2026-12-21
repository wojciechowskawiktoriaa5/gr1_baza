import streamlit as st
import pandas as pd
import magazyn

# Ustawienia strony
st.set_page_config(
    page_title="System Zarządzania Magazynem",
    page_icon="📦",
    layout="centered"
)

st.title("📦 System Magazynowy - Elektronika")
st.write("Etap 1: Dane przechowywane wyłącznie w pamięci sesji (st.session_state).")

# Inicjalizacja danych w sesji (generowane tylko raz na sesję)
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

# Formularz operacji magazynowych
st.subheader("Wprowadź operację")
with st.form(key="formularz_operacji", clear_on_submit=False):
    # Pole wyboru lub wpisania towaru
    lista_towarow = list(st.session_state["towary"]["nazwa"].unique())
    
    # Umożliwiamy wybór z listy lub wpisanie nowej nazwy
    towar_wybrany = st.selectbox("Wybierz istniejący towar:", ["-- Nowy towar --"] + lista_towarow)
    towar_wpisany = st.text_input("Lub wpisz nazwę nowego towaru:")
    
    # Ustalamy ostateczną nazwę towaru
    if towar_wybrany != "-- Nowy towar --":
        nazwa_towaru = towar_wybrany
    else:
        nazwa_towaru = towar_wpisany
        
    ilosc = st.number_input("Ilość:", min_value=1, value=1, step=1)
    operacja = st.selectbox("Rodzaj operacji:", ["Przyjęcie", "Wydanie"])
    
    submit_button = st.form_submit_button(label="Wykonaj")

# Obsługa zatwierdzenia formularza
if submit_button:
    if not nazwa_towaru.strip():
        st.error("Błąd: Nazwa towaru nie może być pusta!")
    else:
        try:
            if operacja == "Przyjęcie":
                st.session_state["towary"] = magazyn.przyjecie(
                    st.session_state["towary"],
                    nazwa_towaru,
                    ilosc
                )
                st.success(f"Pomyślnie przyjęto {ilosc} szt. towaru: \"{nazwa_towaru}\".")
            elif operacja == "Wydanie":
                st.session_state["towary"] = magazyn.wydanie(
                    st.session_state["towary"],
                    nazwa_towaru,
                    ilosc
                )
                st.success(f"Pomyślnie wydano {ilosc} szt. towaru: \"{nazwa_towaru}\".")
        except ValueError as e:
            # Pokazanie błędu rzuconego z logiki magazyn.py
            st.error(str(e))

# Prezentacja aktualnego stanu magazynu
st.subheader("Aktualny stan magazynowy")
st.dataframe(
    st.session_state["towary"],
    use_container_width=True,
    hide_index=True
)
''')
print("Plik app.py został pomyślnie utworzony.")
