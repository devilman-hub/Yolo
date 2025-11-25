









Notas Miércoles 29 de Octubre del 2025 --- Inteligencia Artificial.





Red Neuronal es una unión de varias neuronas.



Cuando se está hablando de Redes Neuronales Machine Learning.



Machine Learning: Campo de aprendizaje, donde se mide por épocas para predecir el futuro.





36 Capas de Neuronas.



Red Neuronal Compleja: Entrada y Salida.



Capas imprescindibles, o sea que siempre deben existir.



Neurona Simple (Una sola) y Neurona Compleja (Varias capas, pueden ser millones y millones).



Capas ocultas o capas intermedias.



Perceptrón es una red neuronal que tiene varias capas ocultas. Por lo que se puede decir que es un perceptrón multicapa.



Perceptrón sin capas ocultas es uno simple.



Conjunto de neuronas se le llama Perceptrón, que es un conjunto básico.



Depende de la tarea que se quiera hacer, dependen la cantidad de neuronas.



Cada neurona toma decisiones dependiendo de las variables.



Cada raya que se conecta entre neuronas, se llama Peso. Ese Peso es un número. Y cada neurona tiene un sesgo. 



Función de Activación, mira la entrada, mira el número que más se acerca y se activa la neurona con el número, se activa el Peso y el Sesgo de la Neurona, tomando el camino de activación.



La neurona hace la sumatoria de un producto escalar, que es en vectores, por lo que lo descomprime en vector. 



Para configurar los Pesos y los Sesgos se cambian con las épocas. Son aleatorios, pero para que dé el resultado esperado es modificando las épocas. 



Productos Vectoriales Escalares.



Valor de Entrada y Salida - La IA ajusta los datos.



Capas no densas cuando los caminos llevan de un lado a otro lado.



¿Cuándo parar? De volver los números aleatorios. 



Optimizador -----> ¿Qué es lo que mide? Nivel de Entrenamiento del Modelo.

Es imposible que llegue a cero, porque un círculo no es perfecto.



Descenso por la gradiente (Descenso por la geometría).



Cuando asciende en el diagrama, empieza a dejar de entrenar y empieza a generar errores y eso se llama: SOBREENTRENAMIENTO.



Cuando el número de entrada es muy grande -----> Se Tokeniza para convertirlo en algo más pequeño, entonces el texto lo transforma a números -----> Vectores. Cuando hay varios vectores se le llama Matriz.



\- Embedding -----> Matriz de Tokens. Los Embeddings son las palabras que han sido ingresadas.



\- Temperatura ------> Medir la intención.



Tokenizar: desgloarlo de manera pequeña.



\- Error cuadrático: 



Batch Size: el número que se cambia en cada época.



Modelo clasfica -- Mdoelo clasificador. Luego pasa a otra red neuronal. 



Red Convolucional ------> Capas Convolucionales -----> Comprender problemas lineales. También hay función de activación, para realizar la imagen.



Capa de Convolución (Neuronas más complejas, analizan el pixel y le dan la forma pixel a pixel) Bosquejo de Imagen. -----> Capa de Agrupación -----> Realizan la imagen. --------> Extraen características de una imagen.



Ingeniería de Prompts.



Ingeniería de Tokenización.



Multimodal.



Con los modelos se puede identificar objetos (Perros, Gatos, Personas), pero cada objeto debe estar contenido en una clase.



Clase Persona, objeto Hombre y Mujer.



Modelo de posición del objeto en el espacio. Posición en el espacio. Detención de objetos en tiempo real.



PipeLine.







**Machine Learning**.



**Creación de Datos** (Dataset). -----> Tres tipos de Datos: Los de Entrenamiento, Validación y Testeo.



**Entrenamiento**. -----> Modelo, Optimizador, Modelo de Activación, Raíz del Error Cuadrático Medio (MSE). 



**Inferencia**. ------> Se prueba el modelo a funcionar.





¿Por qué se usa **Machine Learning**?



**Función de Pérdida**: El MSE es una de las funciones más comunes de pérdida en modelos de **regresión**. El objetivo del entrenamiento es minimizar la pérdida.



**Optimización con gradiente descendente**: Al minimizar el MSE, el modelo ajusta sus parámetros para mejorar la precisión de las predicciones.



**Sensibilidad a errores grandes**: Como los errores se elevan al cuadrado, los errores grandes tienen un impacto mayor, lo que ayuda a evitar predicciones muy alejadas del valor real.



**EJEMPLO DE PÉRDIDA DE INFORMACIÓN.**



Supón que estás entrenando un modelo para predecir precios de casas. Si el modelo predice $200,000 y el precio real es $210,000:

\\text{Error cuadrático} = (210,000 - 200,000)^2 = 100,000,000

Este valor se suma con otros errores y se promedia para obtener el MSE total.













