with open("entrada.txt", "w", encoding="utf-8") as f:
    f.write("Hola, este es un texto de prueba.\nEspero que se convierta en mayúsculas.")

#Propuesto 5.py
import re
def leer_archivo(nombre_archivo: str) -> str:
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
            if not contenido.strip():
                raise ValueError("El archivo está vacío.")
            return contenido
    except FileNotFoundError:
        raise FileNotFoundError(f"El archivo '{nombre_archivo}' no existe.")
    except Exception as e:
        raise RuntimeError(f"Error al leer el archivo: {e}")
def validar_texto(texto: str) -> bool:
    patron = r'^[\w\s.,;:¡!¿?\-()"\']+$'
    return bool(re.match(patron, texto, re.UNICODE))
def escribir_archivo(nombre_archivo: str, contenido: str) -> None:
    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            archivo.write(contenido)
    except Exception as e:
        raise RuntimeError(f"Error al escribir en el archivo: {e}")
def main():
    archivo_entrada = "entrada.txt"
    archivo_salida = "salida.txt"
    try:
        texto = leer_archivo(archivo_entrada)
        if not validar_texto(texto):
            raise ValueError("El archivo contiene caracteres no permitidos.")
        texto_mayusculas = texto.upper()
        escribir_archivo(archivo_salida, texto_mayusculas)
        print(f" Proceso completado. Revisa el archivo '{archivo_salida}'.")
    except Exception as e:
        print(f" Ocurrió un error: {e}")
if __name__ == "__main__":
    main()
