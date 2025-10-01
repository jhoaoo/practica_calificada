def crear_archivo_empleados():
    try:
        with open("empleados.txt", "w", encoding="utf-8") as archivo:
            archivo.write("Juan Perez,2500,Analista\n")
            archivo.write("Maria Lopez,3200,Desarrolladora\n")
            archivo.write("Carlos Ramirez,2800,Tester\n")
            archivo.write("Ana Torres,4000,Gerente\n")
        print(" El archivo 'empleados.txt' fue creado correctamente.")
    except Exception as e:
        print(f" Ocurrió un error al crear el archivo: {e}")
if __name__ == "__main__":
    crear_archivo_empleados()

#propuesto7.py
import re
class Empleado:
    def __init__(self, nombre: str, salario: float, cargo: str):
        self.nombre = nombre
        self.salario = salario
        self.cargo = cargo
    def __str__(self) -> str:
        return f"{self.nombre} - {self.cargo} - S/. {self.salario:.2f}"
def leer_archivo(nombre_archivo: str) -> list[str]:
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()
            if not lineas:
                raise ValueError("El archivo está vacío.")
            return lineas
    except FileNotFoundError:
        raise FileNotFoundError(f"El archivo '{nombre_archivo}' no existe.")
    except Exception as e:
        raise RuntimeError(f"Error al leer el archivo: {e}")
def procesar_linea(linea: str) -> Empleado:
    patron = r"^([^,]+),(\d+(?:\.\d+)?),([^,]+)$"
    match = re.match(patron, linea.strip())
    if not match:
        raise ValueError(f"Formato incorrecto en la línea: {linea.strip()}")
    nombre, salario, cargo = match.groups()
    return Empleado(nombre.strip(), float(salario), cargo.strip())
def crear_lista_empleados(nombre_archivo: str) -> list[Empleado]:
    empleados = []
    lineas = leer_archivo(nombre_archivo)
    for linea in lineas:
        try:
            empleado = procesar_linea(linea)
            empleados.append(empleado)
        except ValueError as e:
            print(f" Advertencia: {e}")
    return empleados
def main():
    archivo = "empleados.txt"
    try:
        lista_empleados = crear_lista_empleados(archivo)
        if not lista_empleados:
            raise ValueError("No se pudieron crear empleados a partir del archivo.")
        print(" Lista de empleados creada con éxito:\n")
        for emp in lista_empleados:
            print(emp)
    except Exception as e:
        print(f" Ocurrió un error: {e}")
if __name__ == "__main__":
    main()
