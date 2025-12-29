import streamlit as st
from db.database import get_connection
import pandas as pd

st.title("🏫 Chef de Département")

#conn = get_connection()

dept = st.selectbox("Choisir département", ["INFO", "MATH", "PHY"])
if dept:
    # Conflits par formation
    df_conflicts = pd.read_sql(f"""
        SELECT f.nom AS formation, COUNT(c.id) AS nb_conflits
        FROM conflits c
        JOIN formations f ON c.formation_id = f.id
        WHERE f.dept_id = '{dept}'
        GROUP BY f.nom
    """, conn)
    st.subheader("Conflits par formation")
    st.dataframe(df_conflicts)

    # Bouton validation EDT
    if st.button("✅ Valider EDT Département"):
        st.success(f"EDT du département {dept} validé")
