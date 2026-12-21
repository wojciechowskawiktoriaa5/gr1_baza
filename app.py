import streamlit as st
import pandas as pd
import magazyn

st.set_page_config(
    page_title="System Zarządzania Magazynem",
    page_icon="📦",
    layout="centered"
)

st.title("📦 System Magazynowy - Elektronika")
st.write("Etap 1: Dane przechowywane wyłącznie w pamięci sesji (st.session_state).")

if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

st.subheader("Wprowadź operację")
with st.form(key="formularz_operacji", clear_on_submit=False):
    lista_towarow = list(st.session_state["towary"]["nazwa"].unique())
    towar_wybrany = st.selectbox("Wybierz istniejący towar:", ["-- Nowy towar --"] + lista_towarow)
    towar_wpisany = st.text_input("Lub wpisz nazwę nowego towaru:")
    
    if towar_wybrany != "-- Nowy towar --":
        nazwa_towaru = towar_wybrany
    else:
        nazwa_towaru = towar_wpisany
        
    ilosc = st.number_input("Ilość:", min_value=1, value=1, step=1)
    operacja = st.selectbox("Rodzaj operacji:", ["Przyjęcie", "Wydanie"])
    submit_button = st.form_submit_button(label="Wykonaj")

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
                st.success(f"Pomyślnie przyjęto {ilosc} szt. towaru: '{nazwa_towaru}'.")
            elif operacja == "Wydanie":
                st.session_state["towary"] = magazyn.wydanie(
                    st.session_state["towary"],
                    nazwa_towaru,
                    ilosc
                )
                st.success(f"Pomyślnie wydano {ilosc} szt. towaru: '{nazwa_towaru}'.")
        except ValueError as e:
            st.error(str(e))

st.subheader("Aktualny stan magazynowy")
st.dataframe(
    st.session_state["towary"],
    use_container_width=True,
    hide_index=True
)
"""
