import re
def solicitar_datos():
    while True:
        try:
            archivo_origen = input("Ingrese el nombre del archivo de texto origen: ").strip()
            if not archivo_origen.endswith(".txt"):
                raise ValueError("El archivo debe tener extensión .txt")

            texto_buscar = input("Ingrese el texto a buscar: ").strip()
            if not texto_buscar:
                raise ValueError("El texto a buscar no puede estar vacío")

            texto_reemplazar = input("Ingrese el texto a reemplazar: ").strip()
            if not texto_reemplazar:
                raise ValueError("El texto de reemplazo no puede estar vacío")

            archivo_destino = input("Ingrese el nombre del archivo destino: ").strip()
            if not archivo_destino.endswith(".txt"):
                raise ValueError("El archivo destino debe tener extensión .txt")

            return archivo_origen, texto_buscar, texto_reemplazar, archivo_destino

        except ValueError as e:
            print(f"Error: {e}. Intente nuevamente.\n")

def procesar_archivo(archivo_origen, texto_buscar, texto_reemplazar, archivo_destino):
    reemplazos_totales = 0

    try:
        with open(archivo_origen, "r", encoding="utf-8") as f_origen, \
             open(archivo_destino, "w", encoding="utf-8") as f_destino:

            for linea in f_origen:
                # Usamos re.subn para reemplazar y contar los cambios
                nueva_linea, num_reemplazos = re.subn(texto_buscar, texto_reemplazar, linea)
                f_destino.write(nueva_linea)
                reemplazos_totales += num_reemplazos

    except FileNotFoundError:
        print(f"Error: El archivo '{archivo_origen}' no existe.")
        return None
    except PermissionError:
        print(f"Error: No tiene permisos para acceder a '{archivo_origen}' o '{archivo_destino}'.")
        return None
    except Exception as e:
        print(f"Error inesperado: {e}")
        return None

    return reemplazos_totales
def main():
    print("=== PROGRAMA DE REEMPLAZO DE TEXTO ===\n")

    archivo_origen, texto_buscar, texto_reemplazar, archivo_destino = solicitar_datos()

    reemplazos = procesar_archivo(archivo_origen, texto_buscar, texto_reemplazar, archivo_destino)

    if reemplazos is not None:
        print(f"\nProceso completado. Se realizaron {reemplazos} reemplazo(s).")
        print(f"El resultado se guardó en: {archivo_destino}")
if __name__ == "__main__":
    main()
