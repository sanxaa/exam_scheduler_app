# db/database.py
import mysql.connector
from mysql.connector import Error

def get_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            database="exam_planning",  
            user="root",               
            password=""            
        )
        if conn.is_connected():
            print("Connexion a MySQL reussie")
        return conn
    except Error as e:
        print("Erreur lors de la connexion a MySQL", e)
        return None
