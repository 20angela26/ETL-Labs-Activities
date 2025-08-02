import sqlite3
import pandas as pd

def query_vehicles_after_2015(db_name):  # ← parámetro corregido
    # Conectarse a la base de datos
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    # Escribir y ejecutar la consulta
    query = """
    SELECT * FROM used_cars
    WHERE year_of_manufacture > 2015;
    """
    cursor.execute(query)

    # Obtener los resultados en un DataFrame
    results = cursor.fetchall()
    columns = [description[0] for description in cursor.description]
    df = pd.DataFrame(results, columns=columns)

    # Cerrar conexión
    conn.close()

    return df

# Para probar la función:
if __name__ == "__main__":
    resultado = query_vehicles_after_2015("Used_Cars.db")  # ← el archivo real de tu base de datos
    print(resultado)
