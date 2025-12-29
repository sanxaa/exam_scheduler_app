import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="exam_planning",
        user="postgres",
        password="1234"
    )
