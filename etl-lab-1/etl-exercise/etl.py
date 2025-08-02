import glob 
import pandas as pd 
import xml.etree.ElementTree as ET 
from datetime import datetime

import warnings
warnings.filterwarnings('ignore')  # Suppress all warnings

def extract(): 
    extracted_data = pd.DataFrame(columns=['car_model','year_of_manufacture','price','fuel'])  
    
    csv_files = glob.glob("data/*.csv")
    print(f"CSV encontrados: {csv_files}")

    for csv_file in csv_files:
        df = pd.read_csv(csv_file)
        print(f"CSV leido: {csv_file}, {len(df)} filas")
        extracted_data = pd.concat([extracted_data, df], ignore_index=True)

    json_files = glob.glob("data/*.json")
    print(f"JSON encontrados: {json_files}")

    for json_file in json_files:
        df = pd.read_json(json_file, lines=True)
        print(f"JSON leido: {json_file}, {len(df)} filas")
        extracted_data = pd.concat([extracted_data, df], ignore_index=True)

    xml_files = glob.glob("data/*.xml")
    print(f"XML encontrados: {xml_files}")

    for xml_file in xml_files:
        tree = ET.parse(xml_file)
        root = tree.getroot()
        for car in root:
            try:
                car_model = car.find("car_model").text
                year = int(car.find("year_of_manufacture").text)
                price = float(car.find("price").text)
                fuel = car.find("fuel").text
                extracted_data = pd.concat([extracted_data, pd.DataFrame([{
                    'car_model': car_model,
                    'year_of_manufacture': year,
                    'price': price,
                    'fuel': fuel
                }])], ignore_index=True)
            except Exception as e:
                print(f"Error al leer XML: {e}")
    
    print("Total de datos extraídos:", len(extracted_data))
    return extracted_data


def transform(data): 
    # Limpiar la columna 'price' (por si hay espacios, strings, símbolos)
    data['price'] = data['price'].astype(str).str.replace(r'[\$,]', '', regex=True).str.strip()

    # Convertir a numérico (si hay algo como "N/A" se convertirá a NaN)
    data['price'] = pd.to_numeric(data['price'], errors='coerce')

    # Redondear (solo si ya son numéricos)
    data['price'] = data['price'].round(2)

        
    return data

def load_to_csv(df, csv_path):
    ''' This function saves the final dataframe as a `CSV` file 
    in the provided path. Function returns nothing.'''
    df.to_csv(csv_path)

def load_to_db(df, sql_connection, table_name):
    ''' This function saves the final dataframe as a database table
    with the provided name. Function returns nothing.'''
    df.to_sql(table_name, sql_connection, if_exists='replace', index=False)