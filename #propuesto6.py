with open("entrada.txt", "w", encoding="utf-8") as f:
    f.write("Python es divertido y Python es poderoso.\n"
            "El aprendizaje de Python abre muchas oportunidades en programación.\n"
            "La práctica constante hace al maestro.")

#propuesto6.py
import re
from collections import Counter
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
def extraer_palabras(texto: str) -> list[str]:
    return re.findall(r"\b\w+\b", texto.lower(), re.UNICODE)
def obtener_palabras_unicas(palabras: list[str]) -> list[str]:
    contador = Counter(palabras)
    return [palabra for palabra, frecuencia in contador.items() if frecuencia == 1]
def escribir_archivo(nombre_archivo: str, palabras: list[str]) -> None:
    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            for palabra in palabras:
                archivo.write(palabra + "\n")
    except Exception as e:
        raise RuntimeError(f"Error al escribir en el archivo: {e}")
def main():
    archivo_entrada = "entrada.txt"
    archivo_salida = "salida.txt"
    try:
        texto = leer_archivo(archivo_entrada)
        palabras = extraer_palabras(texto)
        if not palabras:
            raise ValueError("No se encontraron palabras válidas en el archivo.")
        palabras_unicas = obtener_palabras_unicas(palabras)
        if not palabras_unicas:
            raise ValueError("No hay palabras únicas en el texto.")
        escribir_archivo(archivo_salida, palabras_unicas)
        print(f" Proceso completado. Se exportaron {len(palabras_unicas)} palabras únicas a '{archivo_salida}'.")
    except Exception as e:
        print(f" Ocurrió un error: {e}")
if __name__ == "__main__":
    main()
