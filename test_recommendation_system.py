import unittest

from recommendation_system import CATALOGO, recomendar_peliculas


class PruebasRecomendador(unittest.TestCase):
    def test_catalogo_contiene_al_menos_quince_peliculas(self):
        self.assertGreaterEqual(len(CATALOGO), 15)

    def test_devuelve_tres_recomendaciones_sin_el_titulo_consultado(self):
        recomendaciones = recomendar_peliculas("Inception")

        self.assertEqual(len(recomendaciones), 3)
        self.assertNotIn("Inception", recomendaciones)
        self.assertEqual(len({nombre.casefold() for nombre in recomendaciones}), 3)

    def test_busqueda_no_distingue_mayusculas_ni_espacios_exteriores(self):
        recomendaciones = recomendar_peliculas("  inception  ")

        self.assertEqual(len(recomendaciones), 3)
        self.assertNotIn("Inception", recomendaciones)

    def test_rechaza_titulo_vacio(self):
        with self.assertRaises(ValueError):
            recomendar_peliculas("   ")

    def test_rechaza_titulo_que_no_existe(self):
        with self.assertRaises(ValueError):
            recomendar_peliculas("Pelicula inventada")

    def test_omite_titulos_repetidos_en_el_catalogo(self):
        catalogo_con_repetidos = [
            {"titulo": "Consulta", "generos": ["drama"]},
            {"titulo": "Consulta", "generos": ["drama"]},
            {"titulo": "Vecina", "generos": ["drama"]},
            {"titulo": "Otra", "generos": ["drama"]},
            {"titulo": "Distinta", "generos": ["comedia"]},
            {"titulo": "Final", "generos": ["accion"]},
        ]

        recomendaciones = recomendar_peliculas("Consulta", catalogo_con_repetidos)

        self.assertEqual(len(recomendaciones), 3)
        self.assertEqual(len({nombre.casefold() for nombre in recomendaciones}), 3)
        self.assertNotIn("Consulta", recomendaciones)


if __name__ == "__main__":
    unittest.main()
