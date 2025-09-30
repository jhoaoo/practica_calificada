import csv
class Libro:
    def __init__(self, titulo: str, autor: str, paginas: int):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
    def __str__(self) -> str:
        return f"Título: {self.titulo}, Autor: {self.autor}, Páginas: {self.paginas}"
def ingresar_libro() -> Libro:
    while True:
        try:
            titulo = input("Ingrese el título del libro: ").strip()
            if not titulo:
                raise ValueError("El título no puede estar vacío.")

            autor = input("Ingrese el autor del libro: ").strip()
            if not autor:
                raise ValueError("El autor no puede estar vacío.")

            paginas = int(input("Ingrese el número de páginas: "))
            if paginas <= 0:
                raise ValueError("El número de páginas debe ser positivo.")

            return Libro(titulo, autor, paginas)

        except ValueError as e:
            print(f"Error: {e}. Intente nuevamente.\n")
def mostrar_libros(libros: list[Libro]):
    print("\n=== LISTA DE LIBROS ===")
    for i, libro in enumerate(libros, start=1):
        print(f"{i}. {libro}")
def exportar_csv(libros: list[Libro], archivo: str = "libros.csv"):
    try:
        with open(archivo, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)

            writer.writerow(["Título", "Autor", "Páginas"])
            for libro in libros:
                writer.writerow([libro.titulo, libro.autor, libro.paginas])

        print(f"\nArchivo '{archivo}' generado con éxito.")

    except PermissionError:
        print(f"No tiene permisos para escribir en el archivo '{archivo}'.")
    except Exception as e:
        print(f"Error inesperado al generar el archivo: {e}")
def main():
    print("=== PROGRAMA DE LIBROS ===\n")

    libros = []

    while True:
        libro = ingresar_libro()
        libros.append(libro)

        continuar = input("\n¿Desea ingresar otro libro? (s/n): ").strip().lower()
        if continuar != "s":
            break
    mostrar_libros(libros)
    exportar_csv(libros)
if __name__ == "__main__":
    main()
