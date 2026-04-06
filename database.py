import mysql.connector
import pandas as pd

def conectar():
    conexion = mysql.connector.connect(
     host="localhost",
     user = "root",
     password = "",
     database = "trabajo"
    )
    return conexion

#Obtener usuarios 
def obtenerusuarios(username):
         #Conectar a la base bd
        conn = conectar()
        cursor = conn.cursor(dictionary=True)

        #Buscar el usuario en la bd
        cursor.execute("SELECT * FROM Usuarios WHERE username=%s",(username,))
        usuario = cursor.fetchone()
        conn.close()
        
#Obtener los estudiantes
def obtenerestudiantes():
    conn = conectar()
    query = "SELECT * FROM estudiantes"
    df = pd.read_sql(query,conn)  
    conn.close() 
    
    return df


if __name__ == "__main__":
    coon = conectar()
    print("Conexion exitosa")
    coon.close()

    
