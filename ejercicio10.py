from __future__ import annotations
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict

ARCHIVO = Path("productos.txt")

class ValidationError(Exception):
    pass

NAME_RX = re.compile(r"^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9][\wÁÉÍÓÚÜÑáéíóúüñ0-9\s.,'-]{1,49}$")

@dataclass
class Producto:
    nombre: str
    precio: float
    cantidad: int

    def __post_init__(self):
        n = self.nombre.strip()
        if not NAME_RX.fullmatch(n):
            raise ValidationError("Nombre de producto inválido (2–50 chars).")
        try:
            p = float(str(self.precio).replace(",", "."))
        except Exception as exc:
            raise ValidationError("Precio debe ser numérico.") from exc
        if p <= 0:
            raise ValidationError("Precio debe ser > 0.")
        try:
            c = int(self.cantidad)
        except Exception as exc:
            raise ValidationError("Cantidad debe ser entera.") from exc
        if c < 0:
            raise ValidationError("Cantidad no puede ser negativa.")
        self.nombre, self.precio, self.cantidad = n, round(p, 2), c

def cargar_productos(ruta: Path = ARCHIVO) -> Dict[str, Producto]:
    productos: Dict[str, Producto] = {}
    if not ruta.exists():
        return productos
    try:
        for i, linea in enumerate(ruta.read_text(encoding="utf-8").splitlines()):
            if i == 0 and linea.strip().lower().startswith("nombre|precio|cantidad"):
                continue
            if not linea.strip():
                continue
            try:
                nombre, precio, cantidad = [x.strip() for x in linea.split("|")]
                prod = Producto(nombre, float(precio), int(cantidad))
                productos[prod.nombre.lower()] = prod
            except Exception as e:
                # Saltar líneas dañadas pero informar
                print(f"Advertencia: línea inválida en archivo (#{i+1}): {e}")
    except OSError as e:
        print(f"No se pudo leer {ruta}: {e}")
    return productos

def guardar_productos(dic: Dict[str, Producto], ruta: Path = ARCHIVO) -> None:
    try:
        lines = ["nombre|precio|cantidad"]
        for prod in dic.values():
            safe_name = prod.nombre.replace("|", "/")
            lines.append(f"{safe_name}|{prod.precio:.2f}|{prod.cantidad}")
        ruta.write_text("\n".join(lines), encoding="utf-8")
    except OSError as e:
        raise OSError(f"No se pudo guardar {ruta}: {e}")

def pedir_nombre_existente(dic: Dict[str, Producto], msg: str) -> str:
    nombre = input(msg).strip()
    key = nombre.lower()
    if key not in dic:
        raise KeyError("Producto no encontrado.")
    return key

def agregar(dic: Dict[str, Producto]) -> None:
    try:
        nombre = input("Nombre: ").strip()
        precio = input("Precio: ").strip()
        cantidad = input("Cantidad: ").strip()
        prod = Producto(nombre, precio, cantidad)
        if prod.nombre.lower() in dic:
            raise ValidationError("Ya existe un producto con ese nombre.")
        dic[prod.nombre.lower()] = prod
        print("Producto agregado.")
    except (ValidationError, ValueError) as e:
        print(f"Error: {e}")

def listar(dic: Dict[str, Producto]) -> None:
    if not dic:
        print("No hay productos registrados.")
        return
    print("\n=== Lista de Productos ===")
    for p in sorted(dic.values(), key=lambda x: x.nombre.lower()):
        print(f"- {p.nombre} | Precio: S/ {p.precio:.2f} | Cantidad: {p.cantidad}")
    print("==========================\n")

def buscar(dic: Dict[str, Producto]) -> None:
    try:
        nombre = input("Nombre a buscar: ").strip().lower()
        prod = dic[nombre]
        print(f"Encontrado: {prod.nombre} | S/ {prod.precio:.2f} | Stock: {prod.cantidad}")
    except KeyError:
        print("Producto no encontrado.")

def actualizar_precio(dic: Dict[str, Producto]) -> None:
    try:
        key = pedir_nombre_existente(dic, "Nombre del producto a actualizar: ")
        nuevo = input("Nuevo precio: ").strip().replace(",", ".")
        p = float(nuevo)
        if p <= 0:
            raise ValidationError("Precio debe ser > 0.")
        dic[key].precio = round(p, 2)
        print("Precio actualizado.")
    except (KeyError, ValueError, ValidationError) as e:
        print(f"Error: {e}")

def eliminar(dic: Dict[str, Producto]) -> None:
    try:
        key = pedir_nombre_existente(dic, "Nombre del producto a eliminar: ")
        eliminado = dic.pop(key)
        print(f"Eliminado: {eliminado.nombre}")
    except KeyError as e:
        print(f"Error: {e}")

def menu() -> None:
    productos = cargar_productos()
    print("=== Sistema de Gestión de Productos ===")
    while True:
        print("1. Agregar producto")
        print("2. Mostrar lista de productos")
        print("3. Buscar producto por nombre")
        print("4. Actualizar precio de un producto")
        print("5. Eliminar producto")
        print("6. Salir")
        opcion = input("Elija una opción [1-6]: ").strip()
        if opcion == "1":
            agregar(productos)
        elif opcion == "2":
            listar(productos)
        elif opcion == "3":
            buscar(productos)
        elif opcion == "4":
            actualizar_precio(productos)
        elif opcion == "5":
            eliminar(productos)
        elif opcion == "6":
            try:
                guardar_productos(productos)
                print(f"Datos guardados en {ARCHIVO.resolve()}")
            except Exception as e:
                print(f"Error al guardar: {e}")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

if __name__ == "__main__":
    menu()
