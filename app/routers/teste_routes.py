from fastapi import APIRouter
import mysql.connector

router = APIRouter()

def get_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="foodtime",
        password="Foodtime@123",
        database="foodtime"
    )

@router.get("/teste")
def listar_teste():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM teste;")
    resultado = cursor.fetchall()
    cursor.close()
    conn.close()
    return resultado
