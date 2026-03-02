"""
Script para generar el ejecutable (.exe) con PyInstaller
Incluye el icono y la carpeta de modelos automáticamente
"""
import os
import subprocess
import sys

def crear_ejecutable():
    print("=" * 60)
    print("CREADOR DE EJECUTABLE - Digit Recognizer AI")
    print("=" * 60)
    
    archivo_principal = "LittleWhiteboard.py"
    icono = "Recursos/app_icon.ico"
    
    if not os.path.exists(archivo_principal):
        print(f"✗ Error: No se encontró {archivo_principal}")
        return False
    
    print(f"\n✓ Archivo principal: {archivo_principal}")
    
    comando = [
        "pyinstaller",
        "--noconfirm",
        "--onedir",
        "--windowed",
        
        # Datos adicionales
        "--add-data", "Modelos;Modelos/",
        "--add-data", "Recursos;Recursos/",
        
        # ✅ CRÍTICO: --collect-all en lugar de --hidden-import para TF y Keras
        "--collect-all", "tensorflow",
        "--collect-all", "keras",
        
        # ✅ CustomTkinter necesita sus assets (imágenes, temas)
        "--collect-all", "customtkinter",
        
        # ✅ PIL completo
        "--collect-all", "PIL",
        
        # Hidden imports adicionales que TF necesita
        "--hidden-import", "numpy",
        "--hidden-import", "PIL._tkinter_finder",
        "--hidden-import", "h5py",
        "--hidden-import", "absl",
        "--hidden-import", "google.protobuf",
    ]
    
    if os.path.exists(icono):
        comando.extend(["--icon", icono])
        print(f"✓ Icono encontrado: {icono}")
    else:
        print(f"⚠ Icono no encontrado: {icono}")
    
    comando.extend([
        "--name", "DigitRecognizer",
        archivo_principal
    ])
    
    print("\n" + "=" * 60)
    print("Generando ejecutable... (esto puede tardar varios minutos)")
    print("=" * 60)
    
    try:
        result = subprocess.run(comando, check=True)
        print("\n✓ ¡Ejecutable creado exitosamente!")
        print("  → dist/DigitRecognizer/DigitRecognizer.exe")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Error al crear el ejecutable: {e}")
        return False
    except FileNotFoundError:
        print("\n✗ PyInstaller no instalado. Usa: pip install pyinstaller")
        return False

if __name__ == "__main__":
    exito = crear_ejecutable()
    sys.exit(0 if exito else 1)