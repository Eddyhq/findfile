# Nombre: Eddy Hoxsas
#!/usr/bin/env python3


from pathlib import Path # Permite manejar rutas de archivos de forma multimedia
import sys # Permite acceder a argumentos de la terminal y funciones del sistema

def contador_apariciones():
    if(len(sys.argv) < 3):
        print("Uso: python FindFile.py <ruta del archivo> <palabra a buscar>")
        # Termina el programa si no se pasan los argumentos requeridos
        sys.exit(1)
    ruta = Path(sys.argv[1]) # Obtiene la ruta del archivo
    coincidencias = sys.argv[2] # Texto que se busca en el archivo


    try:
        with ruta.open('r', encoding='utf-8') as archivoAbierto:
            total_Apariciones = 0
            for linea in archivoAbierto:
                total_Apariciones += linea.count(coincidencias)
        print(f"{coincidencias}:{total_Apariciones}")
        
        # Manejo de errores
    except FileNotFoundError:
        print(f"El archivo '{ruta}' no existe.")
    except PermissionError:
        print(f"No tienes permisos para leer '{ruta}'.")
    except UnicodeDecodeError:
        print(f"No se pudo codificar '{ruta}' como UTF-8")
    except Exception as e:
        print(f"Ocurrio un error: {e}")
contador_apariciones()