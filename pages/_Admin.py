import streamlit as st
from db.database import get_connection
import pandas as pd

st.title("⚙️ Administrateur Examens")

#conn = get_connection()

if st.button("🚀 Générer l'emploi du temps"):
    # Ici on appelle la fonction Python de Personne B qui génère l'EDT
    # Exemple: generate_schedule()
    st.success("EDT généré avec succès")

# Affichage des conflits par département
df_conflicts = pd.read_sql("""
SELECT departement, COUNT(*) AS nb_conflits
FROM conflits
GROUP BY departement
""", conn)

st.subheader("📊 Conflits par département")
st.dataframe(df_conflicts)
