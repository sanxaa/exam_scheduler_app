import streamlit as st
from db.database import get_connection
import pandas as pd

st.title("📊 Vice-Doyen / Doyen")

#conn = get_connection()

# KPIs globaux
total_exams = pd.read_sql("SELECT COUNT(*) AS total FROM examens", conn).iloc[0,0]
st.metric("Nombre total d'examens", total_exams)

# Occupation des salles
occupancy = pd.read_sql("""
SELECT SUM(capacite) AS total_salles
FROM lieu_examen
""", conn).iloc[0,0]
st.metric("Capacité totale salles", occupancy)

# Conflits par département
df_conflicts = pd.read_sql("""
SELECT departement, COUNT(*) AS nb_conflits
FROM conflits
GROUP BY departement
""", conn)
st.subheader("📊 Conflits par département")
st.bar_chart(df_conflicts.set_index("departement"))
