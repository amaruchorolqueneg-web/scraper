from src.scraper import obtener_html, extraer_productos
from src.storage import guardar_csv

def main():
    print("Iniciando scraper...")

    html = obtener_html("http://books.toscrape.com")
    productos = extraer_productos(html)


    print(f"Se extrajeron {len(productos)} productos")

    guardar_csv(productos)


if __name__ == "__main__":
    main()


