import csv 
import os

def guardar_csv(productos, archivo="data/productos.csv"):
    os.makedirs("data", exist_ok=True)


    with open(archivo, "w", newline="", encoding="utf-8") as f:
        campos = ["titulo", "precio", "rating"]
        writer = csv.DictWriter(f, fieldnames=campos)

        writer.writeheader()
        writer.writerows(productos)

    print(f"Se guardaron {len(productos)} productos en {archivo}")

