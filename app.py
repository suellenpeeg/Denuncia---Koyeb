import os
import streamlit as st
import psycopg2
import pandas as pd

st.title("Streamlit + PostgreSQL no Koyeb (Free)")

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    st.error("DATABASE_URL não foi definida nas variáveis do serviço.")
    st.stop()

try:
    conn = psycopg2.connect(DATABASE_URL)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS visitas (
            id SERIAL PRIMARY KEY,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()

    if st.button("Registrar visita"):
        cur.execute("INSERT INTO visitas DEFAULT VALUES RETURNING id, created_at;")
        row = cur.fetchone()
        conn.commit()
        st.success(f"Registrado: id={row[0]}, data={row[1]}")

    cur.execute("SELECT * FROM visitas ORDER BY id DESC LIMIT 10;")
    rows = cur.fetchall()
    df = pd.DataFrame(rows, columns=["id", "created_at"])
    st.dataframe(df)

except Exception as e:
    st.error(f"Erro ao conectar: {e}")
