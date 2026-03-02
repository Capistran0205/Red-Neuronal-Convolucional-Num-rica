# Clasificador de Dígitos con Red Neuronal Convolucional 🧠

Aplicación de escritorio en Python que permite al usuario dibujar un número (0‑9) y obtiene la predicción utilizando un modelo de redes neuronales convolucionales (CNN) entrenado sobre el conjunto MNIST.

El repositorio incluye el código de entrenamiento, la interfaz gráfica, utilidades para generar el icono y un script para crear un ejecutable con PyInstaller.

---

## 📁 Estructura del repositorio

- `LittleWhiteboard.py` – Interfaz gráfica con **CustomTkinter** para dibujar y predecir números.
- `RedCovolucionalNumerica.py` – Script de entrenamiento de la CNN sobre MNIST, incluye funciones de visualización y guardado del modelo.
- `Modelos/` – Carpeta donde se guarda `numeros_convolucional.keras` después del entrenamiento.
- `Recursos/` – Imágenes, iconos y recursos usados en la aplicación.
- `Crear_icono.py` – Convierte una imagen a formato `.ico` para el ejecutable.
- `Generar_ejecutable.py` – Script que ejecuta **PyInstaller** con configuraciones necesarias para empaquetar la aplicación.
- `requirements.txt` – Dependencias de Python.
- `build/` – Directorio generado por PyInstaller al compilar la aplicación.


## 🧩 Instalación y entorno

1. Clona o descarga el repositorio.
2. Crea un entorno virtual (recomendado):
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   source venv/bin/activate  # macOS/Linux
   ```
3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

> **Nota:** La librería `tensorflow` es la más pesada y puede tardar en instalarse. Asegúrate de tener una versión de Python compatible (3.8–3.11).


## 🚀 Uso del proyecto

### Entrenar o regenerar el modelo

```bash
python RedCovolucionalNumerica.py
```

El script descarga automáticamente MNIST, visualiza ejemplos, aplica aumentos de datos y entrena la red convolutional. Al finalizar guarda el modelo en `Modelos/numeros_convolucional.keras`.

### Ejecutar la aplicación de reconocimiento

```bash
python LittleWhiteboard.py
```

Aparecerá una ventana donde puedes dibujar un dígito con el ratón y pulsar *Predecir* para ver el resultado junto con el porcentaje de confianza. Usa *Limpiar* para borrar la pizarra.

### Generar un ejecutable de Windows

1. Asegúrate de tener `pyinstaller` instalado (`pip install pyinstaller`).
2. Ejecuta:
   ```bash
   python Generar_ejecutable.py
   ```

   Esto creará una carpeta `dist/DigitRecognizer/` con `DigitRecognizer.exe`. El icono y los recursos se incluyen automáticamente.

### Crear icono personalizado

Coloca tu imagen en `Recursos/` y modifica `Crear_icono.py` si es necesario.

```bash
python Crear_icono.py
```


## 📌 Notas importantes

- El código maneja rutas relativas de forma robusta usando `resolver_ruta()` para que el ejecutable encuentre el modelo y el icono donde sea que se ejecute.
- Si el modelo no está disponible, la aplicación mostrará un error en la consola y deshabilitará las predicciones.
- Se utiliza **CustomTkinter** para una interfaz moderna y **Pillow** para el dibujo y preprocesamiento de imágenes.


## 📝 Créditos

Autores: Capistran Ortiz Diego & Baizabal Acosta Ismael

Fecha del proyecto: 19 de febrero de 2026

Fuente original: Gemini (GPT) adaptado a propósito educativo.


---

¡Disfruta experimentando con redes neuronales y reconocimiento de dígitos! 🎉
