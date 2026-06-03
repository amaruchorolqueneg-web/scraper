import requests 
from bs4 import BeautifulSoup

URL = "http://books.toscrape.com"

def obtener_html(url):
    respuesta = requests.get(url)
    return respuesta.text 

def extraer_productos(html):
    soup = BeautifulSoup(html, 'html.parser')
    libros = soup.find_all("article", class_ = "product_pod")


    productos = []
    for libro in libros:
        titulo = libro.h3.a['title']
        precio = libro.find("p", class_ = "price_color").text.strip().replace("Â£", "£")
        rating = libro.p["class"][1]

        
        productos.append({
            "titulo": titulo,
            "precio": precio,
            "rating": rating
        })

    return productos



