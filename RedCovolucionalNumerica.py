# ---------------------------------
# Programa que realiza clasificación múltiple (4 categorías/clases), usando dos características/variables (features) como entrada
# Genera datos sintéticos
# Se emplea keras
# Usando dos capas ocultas con ReLU
# 19 de Febreo de 2026
# Apoyado: https://youtu.be/4sWhhQwHqug?si=8HHl7MvVqTn0HnuR Adaptado de: https://colab.research.google.com/drive/1NUWKrIDDaLS-K539TGEsRk9ch28YDGCm?usp=sharing#scrollTo=ieoOy8Kp_DSL
# Autores: Capistran Ortiz Diego y Baizabal Acosta Ismael

# ---------------------------------
# Imports necesarios para el proyecto de red neuronal convolucional
import tensorflow as tf
from tensorflow.keras.datasets import mnist
import numpy as np
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import matplotlib.pyplot as plt

# Función para descarga, carga y procesado de los datos para el modelo
def cargar_y_preprocesar_datos():
    """
    Carga el set de datos MNIST y aplica las transformaciones necesarias 
    para que la red neuronal pueda procesarlos.
    """
    (X_entrenamiento, Y_entrenamiento), (X_pruebas, Y_pruebas) = mnist.load_data()

    # Redimensionar para definir explícitamente el canal de color (escala de grises)
    X_entrenamiento = X_entrenamiento.reshape(X_entrenamiento.shape[0], 28, 28, 1)
    X_pruebas = X_pruebas.reshape(X_pruebas.shape[0], 28, 28, 1)

    # One-hot encoding: convierte etiquetas enteras en vectores binarios
    Y_entrenamiento = to_categorical(Y_entrenamiento, 10)
    Y_pruebas = to_categorical(Y_pruebas, 10)

    # Normalización: convierte valores de píxeles (0-255) a punto flotante (0.0-1.0)
    X_entrenamiento = X_entrenamiento.astype('float32') / 255.0
    X_pruebas = X_pruebas.astype('float32') / 255.0

    return X_entrenamiento, Y_entrenamiento, X_pruebas, Y_pruebas
# Función la cual gráfica el conjunto de imágenes del dataset
def graficar_muestra_original(X, Y, filas=2, columnas=8):
    """
    Despliega una cuadrícula visual con una muestra de las imágenes originales 
    y sus respectivas etiquetas.
    """
    num = filas * columnas
    imagenes = X[0:num]
    etiquetas = Y[0:num]
    
    # Ciclo para mostrar las imágenes dentro del gráfico a forma de matriz
    fig, axes = plt.subplots(filas, columnas, figsize=(1.5*columnas, 2*filas))
    for i in range(num):
        ax = axes[i//columnas, i%columnas]
        ax.imshow(imagenes[i].reshape(28,28), cmap='gray_r')
        ax.set_title('Label: {}'.format(np.argmax(etiquetas[i])))
        
    plt.tight_layout()
    plt.show()
# Función para aumentar el conjunto de datos los cuales serviran para mejorar la precisión del modelo
def configurar_aumento_datos(X_entrenamiento):
    """
    Configura el generador de imágenes con parámetros de transformación geométrica 
    para aumentar la variedad del set de datos y prevenir el sobreajuste.
    """
    datagen = ImageDataGenerator(
        rotation_range=30,
        width_shift_range=0.25,
        height_shift_range=0.25,
        zoom_range=[0.5, 1.5]
    )
    # Es necesario ajustar el generador a los datos de entrenamiento
    datagen.fit(X_entrenamiento)
    return datagen
# Función para mostrar la muestra de datos original y la nueva. Solo como fin ilustrativo
def graficar_comparacion_aumento(X, Y, datagen, filas=4, columnas=8):
    """
    Muestra la diferencia entre un lote de imágenes antes y después de pasar 
    por el proceso de aumento de datos (Data Augmentation).
    """
    num = filas * columnas
    
    print('ANTES:\n')
    fig1, axes1 = plt.subplots(filas, columnas, figsize=(1.5*columnas, 2*filas))
    # Ciclo para mostrar las imágenes dentro del gráfico a forma de matriz
    for i in range(num):
        ax = axes1[i//columnas, i%columnas]
        ax.imshow(X[i].reshape(28,28), cmap='gray_r')
        ax.set_title('Label: {}'.format(np.argmax(Y[i])))
    plt.tight_layout()
    plt.show()

    print('DESPUES:\n')
    fig2, axes2 = plt.subplots(filas, columnas, figsize=(1.5*columnas, 2*filas))
    
    # Se extrae un único lote del flujo generado para visualizar las modificaciones
    flujo = datagen.flow(X, Y, batch_size=num, shuffle=False)
    X_batch, Y_batch = next(flujo)
    
    for i in range(num):
        ax = axes2[i//columnas, i%columnas]
        ax.imshow(X_batch[i].reshape(28,28), cmap='gray_r')
        ax.set_title('Label: {}'.format(int(np.argmax(Y_batch[i]))))
        
    plt.tight_layout()
    plt.show()
# Función para definir el modelo de red neuronal, además de iniciar su compilación
def crear_y_compilar_modelo():
    """
    Define la arquitectura de la red neuronal convolucional (CNN) y configura 
    el optimizador y la función de pérdida para su compilación.
    """
    modelo = tf.keras.models.Sequential([
        tf.keras.layers.Conv2D(64, (3,3), activation='relu', input_shape=(28, 28, 1)), # Capa de convolución de entrada con un tamaño de 28x28 y el canal de color
        tf.keras.layers.MaxPooling2D(2, 2), # Capa de agrupación

        tf.keras.layers.Conv2D(128, (3,3), activation='relu'), # Capa de convolución
        tf.keras.layers.MaxPooling2D(2,2), # Capa de agrupación

        tf.keras.layers.Dropout(0.5), # Regularización para evitar memorización (overfitting)
        tf.keras.layers.Flatten(),
        tf.keras.layers.Dense(100, activation='relu'),
        tf.keras.layers.Dense(10, activation="softmax")
    ])

    modelo.compile(
        optimizer= Adam(0.001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    return modelo
# Función para entrenar el modelo de red neuronal convolucional, pasando los datos de entrenamiento, pruebas, el número de epocas y el tamaño del lote
def entrenar_modelo(modelo, datagen, X_entrenamiento, Y_entrenamiento, X_pruebas, Y_pruebas, epocas=120, tamano_lote=32):
    """
    Inicia el ciclo de aprendizaje de la red neuronal pasando el flujo de imágenes 
    generadas y evaluando con el conjunto de pruebas.
    """
    # Genera el iterador de datos infinitos a partir del set de entrenamiento
    data_gen_entrenamiento = datagen.flow(X_entrenamiento, Y_entrenamiento, batch_size=tamano_lote)
    
    # Cálculo exacto de pasos para que el generador sepa cuándo termina una época
    pasos_entrenamiento = int(np.ceil(len(X_entrenamiento) / float(tamano_lote)))
    
    print("Entrenando modelo...")
    history = modelo.fit(
        data_gen_entrenamiento,
        epochs=epocas,
        validation_data=(X_pruebas, Y_pruebas),
        steps_per_epoch=pasos_entrenamiento
    )
    print("Modelo entrenado!")
    return history

def guardar_modelo(modelo, ruta='Modelos/numeros_convolucional.keras'):
    """Exporta el modelo entrenado al almacenamiento local."""
    modelo.save(ruta)
    print(f"Modelo guardado exitosamente en: {ruta}")

# FLujo de ejecución para creación de red neuronal convolucional para identificar 
# los digitos decimales del 0 al 9
if __name__ == "__main__":
    # 1. Preparación de datos
    X_train, Y_train, X_test, Y_test = cargar_y_preprocesar_datos()
    
    # 2. Visualización inicial (Opcional)
    graficar_muestra_original(X_train, Y_train)
    
    # 3. Configuración de aumento de datos
    datagen = configurar_aumento_datos(X_train)
    
    # 4. Visualización de aumento de datos (Opcional)
    graficar_comparacion_aumento(X_train, Y_train, datagen)
    
    # 5. Creación del modelo
    modelo = crear_y_compilar_modelo()
    
    # 6. Entrenamiento
    entrenar_modelo(modelo, datagen, X_train, Y_train, X_test, Y_test, epocas=60, tamano_lote=32)
    
    # 7. Exportación
    guardar_modelo(modelo)