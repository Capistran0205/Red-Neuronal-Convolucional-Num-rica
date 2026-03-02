"""
APLICACIÓN DE PIZARRA PARA CLASIFICAR NÚMEROS DIBUJADOS - XALAPA
=====================================================
Interfaz gráfica moderna con CustomTkinter para indicar al usuario el número que dibujo, siendo desde
el 0 hasta el 9.
- Carga el modelo
- Predice el valor dibujado en el pizarrón

Fuente: Gemini
Autores: Capistran Ortiz Diego y Baizabal Acosta Ismael
Fecha: 19/02/2026
"""
import os
import sys
import customtkinter as ctk
import tkinter as tk
from PIL import Image, ImageDraw
import numpy as np
from tensorflow.keras.models import load_model

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class AppReconocimiento(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- Cargar el modelo al iniciar la app ---
        try:
            # Asegúrate de que el archivo .h5 esté en la misma carpeta que este script
            self.ruta_relativa_modelo = os.path.join("Modelos", "numeros_convolucional.keras")
            self.ruta_absoluta = self.resolver_ruta(self.ruta_relativa_modelo)
            self.modelo = load_model(self.ruta_absoluta)
            print("Modelo cargado correctamente.")
            self.modelo_listo = True
        except:
            print(f"Error: No se encontró 'numeros_convolucional.keras' {type(e).__name__}: {e}.")
            self.modelo_listo = False

        self.title("Digit Recognizer AI")
        self.geometry("400x520")
        self.resizable(False, False)
        
        # --- Establecer el icono de la aplicación ---
        try:
            # CAMBIO: Ahora busca el icono dentro de la carpeta Modelos correctamente resuelta
            ruta_icono = self.resolver_ruta(os.path.join("Recursos", "app_icon.ico"))
            if os.path.exists(ruta_icono):
                self.iconbitmap(ruta_icono)
            else:
                print(f"Icono no encontrado en: {ruta_icono}")
        except Exception as e:
            print(f"Error al cargar el icono: {e}")
            pass

        # Variables de dibujo
        self.brush_size = 18
        self.canvas_width = 280
        self.canvas_height = 280
        
        # Layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.lbl_titulo = ctk.CTkLabel(self, text="Dibuja un Número", font=("Roboto Medium", 20))
        self.lbl_titulo.grid(row=0, column=0, pady=(20, 10))

        self.frame_canvas = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_canvas.grid(row=1, column=0, pady=10)

        self.canvas = tk.Canvas(self.frame_canvas, width=self.canvas_width, height=self.canvas_height,
                                bg="black", highlightthickness=0, cursor="crosshair")
        self.canvas.pack(padx=5, pady=5)
        
        self.image = Image.new("L", (self.canvas_width, self.canvas_height), "black")
        self.draw = ImageDraw.Draw(self.image)

        self.canvas.bind("<B1-Motion>", self.dibujar)
        self.canvas.bind("<Button-1>", self.dibujar)

        self.frame_controles = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_controles.grid(row=2, column=0, pady=20)

        self.btn_limpiar = ctk.CTkButton(self.frame_controles, text="Limpiar", 
                                         fg_color="#E74C3C", hover_color="#C0392B",
                                         command=self.limpiar_canvas, width=100)
        self.btn_limpiar.grid(row=0, column=0, padx=10)

        self.btn_predecir = ctk.CTkButton(self.frame_controles, text="Predecir", 
                                          command=self.predecir_numero, width=100)
        self.btn_predecir.grid(row=0, column=1, padx=10)

        self.lbl_resultado = ctk.CTkLabel(self, text="Predicción: ?", font=("Roboto", 24, "bold"))
        self.lbl_resultado.grid(row=3, column=0, pady=(0, 30))


    def resolver_ruta(self, ruta_relativa):
        """
        Calcula la ruta absoluta sin importar si se ejecuta como script .py 
        o como un ejecutable compilado por PyInstaller.
        """
        if hasattr(sys, '_MEIPASS'):
            # Si es un ejecutable .exe, usa la carpeta temporal de PyInstaller
            directorio_base = sys._MEIPASS
        else:
            # Si es un script normal, usa la carpeta donde está guardado este mismo archivo .py
            directorio_base = os.path.dirname(os.path.abspath(__file__))
        
        return os.path.join(directorio_base, ruta_relativa)

    def dibujar(self, event):
        x, y = event.x, event.y
        r = self.brush_size // 2
        self.canvas.create_oval(x-r, y-r, x+r, y+r, fill="white", outline="white")
        self.draw.ellipse([x-r, y-r, x+r, y+r], fill="white", outline="white")

    def limpiar_canvas(self):
        self.canvas.delete("all")
        self.draw.rectangle([0, 0, self.canvas_width, self.canvas_height], fill="black")
        self.lbl_resultado.configure(text="Predicción: ?")

    def predecir_numero(self):
        if not self.modelo_listo:
            self.lbl_resultado.configure(text="Error: Modelo no cargado")
            return
        try:
            # Preprocesamiento
            img_resized = self.image.resize((28, 28), Image.Resampling.LANCZOS)
            img_array = np.array(img_resized)
            img_final = img_array.reshape(1, 28, 28, 1).astype('float32') / 255.0
            
            # --- CAMBIO 3: Usamos el modelo real ---
            prediccion = self.modelo.predict(img_final)
            numero_ganador = np.argmax(prediccion)
            confianza = np.max(prediccion) * 100 # Porcentaje de seguridad
            
            self.lbl_resultado.configure(text=f"Predicción: {numero_ganador} ({confianza:.1f}%)")
        except Exception as e:
            self.lbl_resultado.configure(text=f"Error: {e}")
            print(f"Error en predicción: {e}")

if __name__ == "__main__":
    app = AppReconocimiento()
    app.mainloop()