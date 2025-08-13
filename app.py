import streamlit as st
import sqlite3

def get_or_create_user_id(name, db_path="laufdaten.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM benutzer WHERE name = ?", (name,))
    result = cursor.fetchone()

    if result:
        user_id = result[0]
    else:
        cursor.execute("INSERT INTO benutzer (name) VALUES (?)", (name,))
        conn.commit()
        user_id = cursor.lastrowid

    conn.close()
    return user_id

# Benutzername abfragen
st.title("🏃‍♂️ Laufanalyse für mehrere Nutzer")
benutzername = st.text_input("Benutzername eingeben", "")

if benutzername:
    user_id = get_or_create_user_id(benutzername)
    st.success(f"Angemeldet als: {benutzername}")
    
    if st.button("🔍 Analyse starten"):
        from analyse import analyse_laufdaten
        analyse_laufdaten(user_id)
