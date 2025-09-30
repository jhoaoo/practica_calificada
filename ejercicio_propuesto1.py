def leer_numeros(archivo: str) -> list[int]:
    numeros = []
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            for linea in f:
                try:
                    numero = int(linea.strip())
                    numeros.append(numero)
                except ValueError:
                    print(f" Advertencia: '{linea.strip()}' no es un número válido y será ignorado.")
    except FileNotFoundError:
        print(f" Error: El archivo '{archivo}' no existe.")
        return []
    except PermissionError:
        print(f" Error: No tiene permisos para leer el archivo '{archivo}'.")
        return []
    return numeros
def filtrar_multiplos(numeros: list[int], n: int) -> list[int]:
    return [num for num in numeros if num % n == 0]
def guardar_resultados(multiplos: list[int], archivo: str = "multiplos.txt"):
    try:
        with open(archivo, "w", encoding="utf-8") as f:
            for m in multiplos:
                f.write(str(m) + "\n")
        print(f"Archivo '{archivo}' generado con éxito.")
    except PermissionError:
        print(f"Error: No tiene permisos para escribir en el archivo '{archivo}'.")
    except Exception as e:
        print(f" Error inesperado: {e}")

def main():
    print("=== PROGRAMA DE MÚLTIPLOS ===\n")

    archivo_entrada = input("Ingrese el nombre del archivo de entrada (ejemplo: entrada_propuesto1.txt): ").strip()
    numeros = leer_numeros(archivo_entrada)
    if not numeros:
        print("No se pudieron leer números válidos. El programa terminará.")
        return
    while True:
        try:
            n = int(input("Ingrese el número n para calcular sus múltiplos: "))
            if n == 0:
                raise ValueError("El número no puede ser 0.")
            break
        except ValueError as e:
            print(f" Error: {e}. Intente nuevamente.\n")

    multiplos = filtrar_multiplos(numeros, n)
    if multiplos:
        print(f"\nSe encontraron {len(multiplos)} múltiplos de {n}.")
        guardar_resultados(multiplos)
    else:
        print(f"\nNo se encontraron múltiplos de {n} en el archivo.")
if __name__ == "__main__":
    main()
