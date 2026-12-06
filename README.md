# Recomendador de películas con GitHub Copilot

Actividad formativa de **Tendencias de Inteligencia Artificial Aplicada (ETVI02)**, INACAP. Cuenta de GitHub: [ale13camp](https://github.com/ale13camp).

El programa recomienda tres películas similares a un título de un catálogo local de 20 películas. Se ejecuta en la terminal y utiliza vecinos cercanos de scikit-learn.

## Preparación y ejecución

Requisitos: Python 3.12, Git y Visual Studio Code. GitHub Copilot se utilizó para generar el código inicial. La cuenta tiene Copilot Free activo; esto no acredita la aprobación del beneficio estudiantil de GitHub Education.

```powershell
git clone https://github.com/ale13camp/AI_Project_Peliculas.git
cd AI_Project_Peliculas
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe recommendation_system.py
```

Si el comando `python` no está disponible, instala Python desde su sitio oficial o selecciona un intérprete instalado. En el equipo de trabajo se creó `.venv` con el intérprete Python 3.12 del entorno de trabajo. Selecciona `.venv\Scripts\python.exe` en VS Code.

Escribe exactamente uno de los títulos del catálogo. La búsqueda ignora mayúsculas y espacios al principio y al final. Un título desconocido o vacío produce un mensaje de entrada inválida.

## Cómo funciona

1. Cada película tiene una lista de géneros asignados manualmente para este ejercicio.
2. `MultiLabelBinarizer` convierte esa lista en un vector binario: cada columna indica si la película pertenece a un género.
3. `NearestNeighbors(metric="cosine", algorithm="brute")` compara el vector de la película elegida con el catálogo.
4. Se recorren los vecinos en orden de distancia y se excluyen el título consultado y los títulos repetidos, hasta obtener tres recomendaciones.

La distancia coseno compara la orientación de los vectores de géneros. Menor distancia significa mayor similitud en esas características. Por ejemplo, dos películas con los mismos géneros tienen distancia cero. Los resultados reflejan la clasificación del catálogo, no una predicción de gustos personales.

La guía muestra `KNeighborsClassifier` para clasificar productos. Aquí se adaptó el enfoque a `NearestNeighbors`, porque el objetivo es recuperar películas similares y no predecir una etiqueta. No se informa una exactitud de clasificación: se comprueba el comportamiento del recomendador.

## Proceso con Copilot

1. Se comprobó el acceso a GitHub Copilot de la cuenta `ale13camp` y se inició sesión con esa cuenta en VS Code.
2. Se creó este repositorio con README y `.gitignore` para Python y se clonó en el equipo.
3. En el chat de GitHub Copilot de VS Code se envió la siguiente solicitud:

> Crea un ejercicio educativo en esta carpeta: recommendation_system.py, requirements.txt y test_recommendation_system.py. Recomienda tres peliculas similares a un titulo elegido de un catalogo local de al menos 15 peliculas, con sklearn.neighbors.NearestNeighbors y generos codificados como caracteristicas. Interfaz sencilla en terminal, mensajes y comentarios en espanol. Valida entradas, excluye el titulo consultado y evita duplicados. Usa funciones importables y main protegido. Incluye pruebas unittest para los casos principales. No ejecutes comandos ni abras terminales; solo crea los archivos mediante herramientas de edicion y explica el algoritmo. No hagas commit ni push.

4. Copilot generó los tres archivos y explicó el algoritmo. Se revisaron el código y las pruebas antes de ejecutar el ejercicio.
5. Se preparó un entorno virtual, se instalaron las dependencias y se registraron las ejecuciones para documentar los resultados reales.

![Solicitud y respuesta de GitHub Copilot en VS Code](evidencias/01_copilot_generacion.png)

## Pruebas

```powershell
.\.venv\Scripts\python.exe -m unittest -v
```

Las pruebas cubren el tamaño mínimo del catálogo, tres recomendaciones diferentes, exclusión del título consultado, búsqueda con mayúsculas y espacios, entrada vacía, título inexistente y tratamiento de títulos repetidos. Los registros de ejecución se guardan en `evidencias/`.

Resultado observado: **6 pruebas aprobadas**. Con la entrada `Inception`, el programa recomendó `The Matrix`, `Jurassic Park` y `Avatar`. Con `Pelicula inventada`, mostró `Entrada no valida: El titulo no esta en el catalogo.`

![Código generado y catálogo local](evidencias/05_codigo_catalogo.png)

![Salida de una ejecución real con Inception, guardada como registro y abierta en VS Code](evidencias/06_resultado_valido.png)

Los archivos [ejecución válida](evidencias/02_ejecucion_valida.txt), [entrada inválida](evidencias/03_entrada_invalida.txt) y [pruebas automatizadas](evidencias/04_pruebas.txt) contienen las salidas reales capturadas del proceso Python. La entrada se suministró al proceso; no se muestra como texto escrito en una terminal interactiva.

## Límites y aprendizaje

El catálogo es pequeño y sus géneros son etiquetas educativas. No se consultan servicios externos, reseñas ni historiales de usuarios. Películas con géneros idénticos empatan; el orden entre empates no representa una preferencia. Si el catálogo no ofrece tres títulos distintos, el programa informa el problema.

GitHub Copilot permite producir una primera implementación mediante instrucciones en lenguaje natural. Su uso exige revisar los resultados, comprender las bibliotecas utilizadas y comprobar las entradas y salidas. Este ejercicio aplica búsqueda por similitud basada en contenido y muestra esa colaboración entre la persona y la herramienta de IA.

## Entrega

La URL de este repositorio se incluye en un documento Word con los datos de la estudiante. Ese documento se entrega en el AAI; la publicación del repositorio no equivale a la entrega en la plataforma.

## Referencias

- Guía de la actividad: ETVI02_U3_S8_AF (1), INACAP, páginas 1–8.
- [Documentación de GitHub Copilot](https://docs.github.com/en/copilot).
- [NearestNeighbors de scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.neighbors.NearestNeighbors.html).
- [MultiLabelBinarizer de scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.MultiLabelBinarizer.html).
