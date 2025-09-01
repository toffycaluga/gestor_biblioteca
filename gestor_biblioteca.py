"""
Gestor de Biblioteca - Evaluación de modulo
--------------------------------------------
Sistema de gestión de biblioteca orientado a objetos con persistencia en archivo de texto. 
incluye:
- Clases: Libro , LibroDigital (herencia) y Biblioteca (colaboracion de objetos).
- Encapsulación con propiedades (getters/setters).
- Polimorfismo: __str__ sobreescrito y comportamiento uniforme para Libro/LibroDigital.
- Manejo de excepsiones para operaciones inválidas.
- Persistencia en archivo biblioteca.txt (Lectura al inicio, escritura al salir).
. Menú en línea de comandos.
Formato de archivo: texto plano con separador de tubería(|).
"""

from __future__ import annotations
from typing import List,Optional, Type
import os
import sys

ARCHIVO_BIBLIOTECA= "biblioteca.txt"
SEPARADOR ="|" #Se usa '|' para permitir comas en los títulos/autores

class Libro:
    """
    Representa un libro físico o genérico en la biblioteca.
    atributos (privados):
        - _titulo (str)
        - _autor (str)
        - _anio (int)
        - _prestado (bool) # True si esta prestado, False si disponible
    """
    TIPO = "LIBRO" # etiqueta de tipo para persistencia
    
    def __init__(self, titulo: str, autor: str, anio: int , prestado: bool=False)->None:
        self.titulo=titulo
        self.autor=autor
        self.anio=anio
        self.prestado=prestado
        
    # ---------Getters/Setters con properties (encapsuación)-------------
    
    @property
    def titulo(self)->str:
        return self._titulo
    
    @titulo.setter
    def titulo(self, valor: str)-> None:
        if not valor or not valor.strip():
            raise ValueError("El título no puede estar vacío.")
        self._titulo = valor.strip()
        
    @property
    def autor(self)->str:
        return self._autor
    
    @autor.setter
    def autor(self, valor: str)-> None:
        if not valor or not valor.strip():
            raise ValueError("El autor no puede estar vacío.")
        self._autor = valor.strip()
    
    @property
    def anio(self) -> int:
        return self._anio

    @anio.setter
    def anio(self, valor: int) -> None:
        try:
            valor_int = int(valor)
        except (TypeError, ValueError):
            raise ValueError("El año debe ser un número entero.")
        if valor_int <= 0:
            raise ValueError("El año debe ser positivo.")
        self._anio = valor_int

    @property
    def prestado(self) -> bool:
        return self._prestado

    @prestado.setter
    def prestado(self, valor: bool) -> None:
        if not isinstance(valor, bool):
            raise ValueError("El estado 'prestado' debe ser booleano.")
        self._prestado = valor
        
        
    # --- Métodos de dominio ---
     # ------------------ Métodos de dominio ------------------
    def marcar_prestado(self) -> None:
        if self.prestado:
            raise RuntimeError(f"El libro '{self.titulo}' ya está prestado.")
        self.prestado = True

    def devolver(self) -> None:
        if not self.prestado:
            raise RuntimeError(f"El libro '{self.titulo}' no estaba prestado.")
        self.prestado = False

    # --------- Representación legible (polimorfismo con LibroDigital) ---------
    def __str__(self) -> str:
        estado = "Prestado" if self.prestado else "Disponible"
        return f"Título: {self.titulo}, Autor: {self.autor}, Año: {self.anio}, Estado: {estado}"

    # --------- Persistencia: serialización/deserialización ---------
    def a_fila(self) -> str:
        """
        Convierte el objeto a una fila de texto para el archivo.
        Formato: TIPO|titulo|autor|anio|prestado
        """
        return SEPARADOR.join([
            self.TIPO,
            self.titulo.replace(SEPARADOR, " "),
            self.autor.replace(SEPARADOR, " "),
            str(self.anio),
            "1" if self.prestado else "0",
        ])

    @classmethod
    def desde_fila(cls: Type['Libro'], fila: str) -> 'Libro':
        """
        Crea una instancia de Libro/LibroDigital desde una fila de texto.
        Detecta el tipo por la primera columna.
        """
        partes = [p.strip() for p in fila.strip().split(SEPARADOR)]
        if len(partes) < 5:
            raise ValueError("Fila inválida (faltan columnas).")
        tipo, titulo, autor, anio_str, prestado_str = partes[:5]

        prestado = prestado_str == "1"
        anio = int(anio_str)

        if tipo == LibroDigital.TIPO:
            if len(partes) < 6:
                raise ValueError("Fila de LibroDigital inválida (falta formato).")
            formato = partes[5]
            return LibroDigital(titulo, autor, anio, formato=formato, prestado=prestado)
        else:
            return Libro(titulo, autor, anio, prestado=prestado)


class LibroDigital(Libro):
    """
    Representa un libro digital (hereda de Libro) y añade el atributo formato (PDF, ePub, etc.).
    """

    TIPO = "LIBRO_DIGITAL"

    def __init__(self, titulo: str, autor: str, anio: int, formato: str, prestado: bool = False) -> None:
        super().__init__(titulo, autor, anio, prestado)
        self.formato = formato

    @property
    def formato(self) -> str:
        return self._formato

    @formato.setter
    def formato(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El formato no puede estar vacío (ej: PDF, ePub).")
        self._formato = valor.strip()

    def __str__(self) -> str:
        base = super().__str__()
        return f"{base}, Formato: {self.formato}"

    def a_fila(self) -> str:
        # Añadimos el formato como última columna
        return SEPARADOR.join([
            self.TIPO,
            self.titulo.replace(SEPARADOR, " "),
            self.autor.replace(SEPARADOR, " "),
            str(self.anio),
            "1" if self.prestado else "0",
            self.formato.replace(SEPARADOR, " "),
        ])


class Biblioteca:
    """
    Administra una colección de libros (Libro/LibroDigital).
    Colaboración: mantiene y opera sobre una lista de objetos Libro.
    """

    def __init__(self) -> None:
        self._libros: List[Libro] = []

    # --------- Operaciones requeridas ---------
    def agregar_libro(self, libro: Libro) -> None:
        if self.buscar_libro(libro.titulo) is not None:
            raise RuntimeError(f"Ya existe un libro con el título '{libro.titulo}'.")
        self._libros.append(libro)

    def eliminar_libro(self, titulo: str) -> None:
        idx = self._indice_por_titulo(titulo)
        if idx is None:
            raise KeyError(f"No se encontró un libro con el título '{titulo}'.")
        self._libros.pop(idx)

    def listar_disponibles(self) -> List[Libro]:
        return [l for l in self._libros if not l.prestado]

    def buscar_libro(self, titulo: str) -> Optional[Libro]:
        for l in self._libros:
            if l.titulo.lower() == titulo.lower():
                return l
        return None

    def marcar_prestado(self, titulo: str) -> None:
        libro = self.buscar_libro(titulo)
        if libro is None:
            raise KeyError(f"No se encontró un libro con el título '{titulo}'.")
        libro.marcar_prestado()

    def devolver_libro(self, titulo: str) -> None:
        libro = self.buscar_libro(titulo)
        if libro is None:
            raise KeyError(f"No se encontró un libro con el título '{titulo}'.")
        libro.devolver()

    # --------- Utilidades internas ---------
    def _indice_por_titulo(self, titulo: str) -> Optional[int]:
        for i, l in enumerate(self._libros):
            if l.titulo.lower() == titulo.lower():
                return i
        return None

    # --------- Persistencia ---------
    def cargar_desde_archivo(self, ruta: str = ARCHIVO_BIBLIOTECA) -> None:
        self._libros.clear()
        if not os.path.exists(ruta):
            # Si no existe, creamos un archivo vacío para mantener la convención del proyecto
            open(ruta, "a", encoding="utf-8").close()
            return

        with open(ruta, "r", encoding="utf-8") as f:
            for linea in f:
                linea = linea.strip()
                if not linea or linea.startswith("#"):
                    continue  # permite comentarios o líneas en blanco
                try:
                    libro = Libro.desde_fila(linea)
                    self._libros.append(libro)
                except Exception as e:
                    # No detenemos la carga completa por una fila inválida.
                    print(f"[ADVERTENCIA] Línea ignorada por error: {e}\n  >> {linea}", file=sys.stderr)

    def guardar_en_archivo(self, ruta: str = ARCHIVO_BIBLIOTECA) -> None:
        with open(ruta, "w", encoding="utf-8") as f:
            # Escribimos cabecera comentada para documentación del formato
            f.write("# Formato: TIPO|titulo|autor|anio|prestado(1/0)|formato(opcional en LibroDigital)\n")
            for libro in self._libros:
                f.write(libro.a_fila() + "\n")


# ===================== Interfaz de usuario (menú CLI) =====================

def pedir(texto: str) -> str:
    return input(texto).strip()

def pedir_int(texto: str) -> int:
    while True:
        dato = input(texto).strip()
        try:
            return int(dato)
        except ValueError:
            print("❌ Debes ingresar un número entero. Intenta nuevamente.")

def seleccionar_formato() -> str:
    formato = input("Formato (ej: PDF, ePub, MOBI): ").strip()
    return formato or "PDF"

def mostrar_menu() -> None:
    print("\n--- Gestor de Biblioteca ---")
    print("1. Agregar libro")
    print("2. Eliminar libro")
    print("3. Ver todos los libros")
    print("4. Buscar libro")
    print("5. Marcar libro como prestado")
    print("6. Devolver libro")
    print("7. Salir")


def main() -> None:
    biblioteca = Biblioteca()
    biblioteca.cargar_desde_archivo()

    while True:
        mostrar_menu()
        opcion = pedir("Elige una opción: ")

        try:
            if opcion == "1":
                print("\nAgregar libro")
                tipo = pedir("¿Libro físico o digital? (f/d): ").lower()
                titulo = pedir("Título: ")
                autor = pedir("Autor: ")
                anio = pedir_int("Año de publicación: ")

                if tipo == "d":
                    formato = seleccionar_formato()
                    libro = LibroDigital(titulo, autor, anio, formato=formato)
                else:
                    libro = Libro(titulo, autor, anio)

                biblioteca.agregar_libro(libro)
                print("✅ Libro agregado correctamente.")

            elif opcion == "2":
                titulo = pedir("Título del libro a eliminar: ")
                biblioteca.eliminar_libro(titulo)
                print("🗑️ Libro eliminado.")

            elif opcion == "3":
                print("\n📚 Libros en la biblioteca:")
                if not biblioteca._libros:
                    print("  (No hay libros cargados)")
                else:
                    for l in biblioteca._libros:
                        print(" -", l)

            elif opcion == "4":
                titulo = pedir("Título a buscar: ")
                libro = biblioteca.buscar_libro(titulo)
                if libro:
                    print("🔎 Encontrado:", libro)
                else:
                    print("No se encontró un libro con ese título.")

            elif opcion == "5":
                titulo = pedir("Título a prestar: ")
                biblioteca.marcar_prestado(titulo)
                print("📖 Marcado como prestado.")

            elif opcion == "6":
                titulo = pedir("Título a devolver: ")
                biblioteca.devolver_libro(titulo)
                print("✅ Libro devuelto.")

            elif opcion == "7":
                print("Guardando cambios y saliendo...")
                biblioteca.guardar_en_archivo()
                print("¡Hasta luego!")
                break

            else:
                print("Opción inválida. Intenta nuevamente.")

        except Exception as e:
            # Capturamos y mostramos cualquier error de dominio/validación
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()