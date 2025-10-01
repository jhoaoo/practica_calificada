from __future__ import annotations
import re
from dataclasses import dataclass
from pathlib import Path
from typing import List

LIBROS_TXT = Path("libros.txt")

class ValidationError(Exception):
    pass

TIT_RX = re.compile(r"^[\wÁÉÍÓÚÜÑáéíóúüñ ,.;:'\"()!?-]{2,120}$")
AUT_RX = re.compile(r"^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ][A-Za-zÁÉÍÓÚÜÑáéíóúüñ .'-]{1,80}$")
ISBN_RX = re.compile(r"^(97[89][- ]?)?\d{1,5}[- ]?\d{1,7}[- ]?\d{1,7}[- ]?[\dxX]$")

@dataclass(frozen=True)
class Libro:
    titulo: str
    autor: str
    anio: int
    isbn: str | None = None

    def __post_init__(self):
        t = self.titulo.strip()
        a = self.autor.strip()
        if not TIT_RX.fullmatch(t):
            raise ValidationError("Título inválido (2–120 caracteres).")
        if not AUT_RX.fullmatch(a):
            raise ValidationError("Autor inválido.")
        if not (1400 <= int(self.anio) <= 2100):
            raise ValidationError("Año fuera de rango (1400–2100).")
        if self.isbn:
            if not ISBN_RX.fullmatch(str(self.isbn).strip()):
                raise ValidationError("ISBN inválido.")
            object.__setattr__(self, "isbn", str(self.isbn).strip())
        object.__setattr__(self, "titulo", t)
        object.__setattr__(self, "autor", a)
        object.__setattr__(self, "anio", int(self.anio))

def guardar_libros(libros: List[Libro], ruta: Path = LIBROS_TXT) -> None:
    try:
        lines = ["titulo|autor|anio|isbn"]
        for l in libros:
            isbn = l.isbn if l.isbn is not None else ""
            # Escapar separador vertical
            fields = [l.titulo.replace("|", "/"), l.autor.replace("|", "/"), str(l.anio), isbn.replace("|", "/")]
            lines.append("|".join(fields))
        ruta.write_text("\n".join(lines), encoding="utf-8")
        print(f"Se guardaron {len(libros)} libros en {ruta.resolve()}")
    except OSError as e:
        raise OSError(f"No se pudo guardar el archivo: {e}")

def pedir_libro() -> Libro:
    t = input("Título: ")
    a = input("Autor: ")
    y = input("Año (1400–2100): ")
    i = input("ISBN (opcional): ").strip() or None
    return Libro(t, a, int(y), i)

def main() -> None:
    print("=== Registro de Libros ===")
    libros: List[Libro] = []
    while True:
        try:
            libro = pedir_libro()
            libros.append(libro)
            print(f"Libro agregado: {libro.titulo} - {libro.autor} ({libro.anio})")
        except (ValidationError, ValueError) as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\nInterrupción. Pasando a guardar...")
            break
        cont = input("¿Agregar otro libro? (s/n): ").strip().lower()
        if not re.fullmatch(r"s(i)?|sí|si", cont):
            break
    try:
        guardar_libros(libros)
    except Exception as e:
        print(f"Error al guardar: {e}")

if __name__ == "__main__":
    main()
