from __future__ import annotations
import re
from dataclasses import dataclass, field
from typing import List

class ValidationError(Exception):
    pass

NAME_RX = re.compile(r"^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ][\wÁÉÍÓÚÜÑáéíóúüñ\s.-]{1,48}$")

@dataclass
class Empleado:
    nombre: str = field(metadata={"desc": "Nombre del empleado"})
    salario: float = field(metadata={"desc": "Salario mensual del empleado"})

    def __post_init__(self):
        if not isinstance(self.nombre, str) or not NAME_RX.fullmatch(self.nombre.strip()):
            raise ValidationError("Nombre inválido. Use solo letras/espacios y 2–49 caracteres.")
        try:
            self.salario = float(self.salario)
        except Exception as exc:
            raise ValidationError("Salario debe ser numérico.") from exc
        if self.salario <= 0:
            raise ValidationError("Salario debe ser > 0.")
        self.nombre = self.nombre.strip()

class GrupoEmpleados:
    def __init__(self) -> None:
        self._empleados: List[Empleado] = []

    def agregar(self, empleado: Empleado) -> None:
        if not isinstance(empleado, Empleado):
            raise TypeError("Solo se pueden agregar objetos Empleado.")
        self._empleados.append(empleado)

    def promedio_salario(self) -> float:
        if not self._empleados:
            raise ZeroDivisionError("No hay empleados en el grupo.")
        total = sum(e.salario for e in self._empleados)
        return round(total / len(self._empleados), 2)

    def __len__(self) -> int:
        return len(self._empleados)

def pedir_empleado() -> Empleado:
    nombre = input("Nombre del empleado: ").strip()
    salario_txt = input("Salario mensual (S/): ").strip().replace(",", ".")
    return Empleado(nombre=nombre, salario=salario_txt)

def main() -> None:
    print("=== Registro de Empleados y Salario Promedio ===")
    grupo = GrupoEmpleados()
    while True:
        try:
            emp = pedir_empleado()
            grupo.agregar(emp)
            print(f"Empleado agregado: {emp.nombre} (S/ {emp.salario:.2f})")
        except (ValidationError, TypeError) as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\nInterrupción detectada. Continuando al cálculo...")
            break

        cont = input("¿Desea agregar otro empleado? (s/n): ").strip().lower()
        if not re.fullmatch(r"s(i)?|sí|si", cont):
            break

    try:
        promedio = grupo.promedio_salario()
        print(f"\nTotal de empleados: {len(grupo)}")
        print(f"Salario promedio: S/ {promedio:.2f}")
    except ZeroDivisionError as e:
        print(f"No se puede calcular el promedio: {e}")

if __name__ == "__main__":
    main()