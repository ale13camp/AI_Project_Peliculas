"""Recomendador sencillo de películas basado en sus géneros."""

from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import MultiLabelBinarizer


CATALOGO = [
    {"titulo": "Inception", "generos": ["ciencia ficcion", "accion", "suspense"]},
    {"titulo": "Interstellar", "generos": ["ciencia ficcion", "aventura", "drama"]},
    {"titulo": "The Matrix", "generos": ["ciencia ficcion", "accion"]},
    {"titulo": "Blade Runner 2049", "generos": ["ciencia ficcion", "drama", "misterio"]},
    {"titulo": "Arrival", "generos": ["ciencia ficcion", "drama", "misterio"]},
    {"titulo": "The Martian", "generos": ["ciencia ficcion", "aventura", "drama"]},
    {"titulo": "Jurassic Park", "generos": ["aventura", "ciencia ficcion", "suspense"]},
    {"titulo": "Avatar", "generos": ["ciencia ficcion", "aventura", "accion"]},
    {"titulo": "Mad Max: Fury Road", "generos": ["accion", "aventura", "ciencia ficcion"]},
    {"titulo": "The Dark Knight", "generos": ["accion", "crimen", "drama"]},
    {"titulo": "Pulp Fiction", "generos": ["crimen", "drama", "suspense"]},
    {"titulo": "The Godfather", "generos": ["crimen", "drama"]},
    {"titulo": "Forrest Gump", "generos": ["drama", "romance", "comedia"]},
    {"titulo": "Titanic", "generos": ["drama", "romance"]},
    {"titulo": "La La Land", "generos": ["musical", "drama", "romance"]},
    {"titulo": "Toy Story", "generos": ["animacion", "aventura", "comedia"]},
    {"titulo": "Finding Nemo", "generos": ["animacion", "aventura", "comedia"]},
    {"titulo": "Coco", "generos": ["animacion", "aventura", "familia"]},
    {"titulo": "Spirited Away", "generos": ["animacion", "fantasia", "aventura"]},
    {"titulo": "The Lord of the Rings", "generos": ["fantasia", "aventura", "accion"]},
]


def recomendar_peliculas(titulo, catalogo=CATALOGO):
    """Devuelve hasta tres peliculas similares a un titulo del catalogo."""
    if not isinstance(titulo, str) or not titulo.strip():
        raise ValueError("Escribe un titulo de pelicula.")

    titulo_buscado = titulo.strip().casefold()
    titulos = [pelicula["titulo"] for pelicula in catalogo]
    coincidencias = [
        indice
        for indice, nombre in enumerate(titulos)
        if nombre.strip().casefold() == titulo_buscado
    ]
    if not coincidencias:
        raise ValueError("El titulo no esta en el catalogo.")

    codificador = MultiLabelBinarizer()
    caracteristicas = codificador.fit_transform(
        [pelicula["generos"] for pelicula in catalogo]
    )
    modelo = NearestNeighbors(metric="cosine", algorithm="brute")
    modelo.fit(caracteristicas)

    # Se consultan todos los vecinos para poder omitir el titulo y los duplicados.
    _, indices = modelo.kneighbors(
        caracteristicas[coincidencias[0]].reshape(1, -1),
        n_neighbors=len(catalogo),
    )
    recomendaciones = []
    titulos_recomendados = set()

    for indice in indices[0]:
        nombre = titulos[indice]
        clave = nombre.strip().casefold()
        if clave == titulo_buscado or clave in titulos_recomendados:
            continue
        recomendaciones.append(nombre)
        titulos_recomendados.add(clave)
        if len(recomendaciones) == 3:
            break

    if len(recomendaciones) < 3:
        raise ValueError("No hay suficientes peliculas distintas para recomendar.")
    return recomendaciones


def main():
    """Muestra el catalogo y solicita un titulo por terminal."""
    print("Catalogo de peliculas:")
    for pelicula in CATALOGO:
        print(f"- {pelicula['titulo']}")

    titulo = input("\nEscribe el titulo que te gusto: ")
    try:
        recomendaciones = recomendar_peliculas(titulo)
    except ValueError as error:
        print(f"Entrada no valida: {error}")
        return

    print("\nTres peliculas que podrian gustarte:")
    for numero, nombre in enumerate(recomendaciones, start=1):
        print(f"{numero}. {nombre}")


if __name__ == "__main__":
    main()
