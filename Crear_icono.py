"""
Script para convertir una imagen a icono .ico
Usa este script si tienes una imagen PNG o JPG que quieras convertir a ICO
"""
from PIL import Image
import os

def crear_icono_desde_imagen(ruta_imagen, ruta_salida="Recursos/app_icon.ico"):
    """
    Convierte una imagen (PNG, JPG) a formato ICO (icono de Windows)
    
    Args:
        ruta_imagen: Ruta a la imagen original
        ruta_salida: Ruta donde se guardará el icono
    """
    try:
        # Abrir la imagen
        img = Image.open(ruta_imagen)
        
        # Redimensionar a 256x256 (tamaño estándar para iconos)
        img = img.resize((256, 256), Image.Resampling.LANCZOS)
        
        # Convertir a RGB si es necesario (algunos formatos pueden tener transparencia)
        if img.mode in ('RGBA', 'LA', 'P'):
            # Crear fondo blanco
            fondo = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            fondo.paste(img, mask=img.split()[3] if img.mode == 'RGBA' else None)
            img = fondo
        
        # Guardar como icono
        img.save(ruta_salida, 'ICO')
        print(f"✓ Icono creado exitosamente: {ruta_salida}")
        return True
    except FileNotFoundError:
        print(f"✗ Error: No se encontró la imagen en {ruta_imagen}")
        return False
    except Exception as e:
        print(f"✗ Error al crear el icono: {e}")
        return False

if __name__ == "__main__":
    # Ejemplo: si tienes una imagen llamada 'logo.png'
    ruta_imagen = "Recursos/LogoApp.png"
    if ruta_imagen:
        crear_icono_desde_imagen(ruta_imagen)
    else:
        print("Abortado.")