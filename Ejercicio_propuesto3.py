class Estudiante:
    def __init__(self, nombre: str, edad: int, genero: str, calificaciones: list[float]):
        self.nombre = nombre
        self.edad = edad
        self.genero = genero
        self.calificaciones = calificaciones if calificaciones else []

    def calcular_promedio(self) -> float:
        if not self.calificaciones:
            return 0.0
        return sum(self.calificaciones) / len(self.calificaciones)
    def __str__(self) -> str:
        return (f"Nombre: {self.nombre}, Edad: {self.edad}, Género: {self.genero}, "
                f"Promedio: {self.calcular_promedio():.2f}")
def ingresar_estudiante() -> Estudiante:
    while True:
        try:
            nombre = input("Ingrese el nombre del estudiante: ").strip()
            if not nombre:
                raise ValueError("El nombre no puede estar vacío.")

            edad = int(input("Ingrese la edad del estudiante: "))
            if edad <= 0:
                raise ValueError("La edad debe ser un número positivo.")

            genero = input("Ingrese el género del estudiante (Masculino/Femenino): ").strip().capitalize()
            if genero not in ["Masculino", "Femenino"]:
                raise ValueError("El género debe ser 'Masculino' o 'Femenino'.")

            # Ingresar notas
            calificaciones = []
            print("Ingrese las calificaciones del estudiante (escriba 'fin' para terminar):")
            while True:
                nota = input("> ")
                if nota.lower() == "fin":
                    break
                try:
                    valor = float(nota)
                    if 0 <= valor <= 20:  # validación tipo Perú
                        calificaciones.append(valor)
                    else:
                        print("La calificación debe estar entre 0 y 20.")
                except ValueError:
                    print(" Entrada no válida. Ingrese un número o 'fin'.")
            return Estudiante(nombre, edad, genero, calificaciones)
        except ValueError as e:
            print(f"Error: {e}. Intente nuevamente.\n")
def main():
    print("=== PROGRAMA DE ESTUDIANTES ===\n")
    estudiantes = []
    while True:
        estudiante = ingresar_estudiante()
        estudiantes.append(estudiante)
        continuar = input("\n¿Desea ingresar otro estudiante? (s/n): ").strip().lower()
        if continuar != "s":
            break
    print("\n=== RESULTADOS ===")
    for est in estudiantes:
        print(est)
if __name__ == "__main__":
    main()
