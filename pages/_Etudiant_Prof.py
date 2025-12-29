import streamlit as st
from db.database import get_connection
import pandas as pd

st.title("🎓 Étudiant / Professeur")

user_type = st.radio("Vous êtes :", ["Étudiant", "Professeur"])
#conn = get_connection()

if user_type == "Étudiant":
    matricule = st.text_input("Matricule étudiant")
    if matricule:
        df = pd.read_sql(f"""
            SELECT e.date_heure, m.nom AS module, l.nom AS salle
            FROM examens e
            JOIN modules m ON e.module_id = m.id
            JOIN lieu_examen l ON e.salle_id = l.id
            JOIN inscriptions i ON i.module_id = m.id
            WHERE i.etudiant_id='{matricule}'
            ORDER BY e.date_heure
        """, conn)
        st.subheader("📅 Votre emploi du temps")
        st.dataframe(df)

else:
    prof_id = st.text_input("ID Professeur")
    if prof_id:
        df = pd.read_sql(f"""
            SELECT e.date_heure, m.nom AS module, l.nom AS salle
            FROM examens e
            JOIN modules m ON e.module_id = m.id
            JOIN lieu_examen l ON e.salle_id = l.id
            WHERE e.prof_id='{prof_id}'
            ORDER BY e.date_heure
        """, conn)
        st.subheader("📅 Votre emploi du temps")
        st.dataframe(df)
