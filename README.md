# Gestor de Biblioteca (OOP + Archivos)

Sistema de gestión de biblioteca desarrollado con **Programación Orientada a Objetos** y **persistencia en archivo de texto**.

## Objetivos cubiertos
- Clases y objetos (`Libro`, `LibroDigital`, `Biblioteca`).
- Encapsulación con `@property` (getters/setters).
- Herencia y **polimorfismo** (`LibroDigital` sobreescribe `__str__`).
- Colaboración entre objetos (`Biblioteca` administra una lista de `Libro`).
- **Manejo de excepciones** para operaciones inválidas.
- **Persistencia** en `biblioteca.txt` (lectura al inicio, escritura al salir).
- Menú CLI con las opciones solicitadas.

---

## Estructura del proyecto
```
gestor_biblioteca.py   # Programa principal
biblioteca.txt         # Archivo de datos (texto plano con '|')
README.md              # Documentación y diagrama de clases
```

---

## Cómo ejecutar
1. (Opcional) Crear y activar un entorno virtual.
2. Ejecutar el programa:
   ```bash
   python gestor_biblioteca.py
   ```
3. Al iniciar, **se cargan** los libros desde `biblioteca.txt` si existe.
4. Al salir con la opción `7`, **se guardan** los cambios en `biblioteca.txt`.

> El archivo usa el formato:  
> `TIPO|titulo|autor|anio|prestado(1/0)|formato(opcional en LibroDigital)`

---

## Menú
```
--- Gestor de Biblioteca ---
1. Agregar libro
2. Eliminar libro
3. Ver todos los libros
4. Buscar libro
5. Marcar libro como prestado
6. Devolver libro
7. Salir
Elige una opción: 
```

---

## Diagrama de clases (Mermaid)

> Puedes visualizarlo en VS Code con la extensión *Markdown Preview Mermaid Support*, en GitHub, o en sitios como mermaid.live.

```mermaid
classDiagram
    class Libro {
      -_titulo: str
      -_autor: str
      -_anio: int
      -_prestado: bool
      +Libro(titulo, autor, anio, prestado=False)
      +titulo: str
      +autor: str
      +anio: int
      +prestado: bool
      +marcar_prestado(): void
      +devolver(): void
      +__str__(): str
      +a_fila(): str
      +desde_fila(fila: str) Libro
    }

    class LibroDigital {
      -_formato: str
      +LibroDigital(titulo, autor, anio, formato, prestado=False)
      +formato: str
      +__str__(): str
      +a_fila(): str
    }

    class Biblioteca {
      -_libros: List~Libro~
      +Biblioteca()
      +agregar_libro(libro: Libro): void
      +eliminar_libro(titulo: str): void
      +listar_disponibles(): List~Libro~
      +buscar_libro(titulo: str): Libro
      +marcar_prestado(titulo: str): void
      +devolver_libro(titulo: str): void
      +cargar_desde_archivo(ruta: str): void
      +guardar_en_archivo(ruta: str): void
    }

    Libro <|-- LibroDigital
    Biblioteca "1" o-- "*" Libro
```

---
![img](./diagrama.png)

## Paso a paso sugerido (para el informe)

1. **Modelado (POO):** definir clases `Libro`, `LibroDigital` (herencia) y `Biblioteca` (composición).
2. **Encapsulación:** usar `@property` para getters/setters y validar entradas (título, autor, año, formato).
3. **Reglas de negocio:**
   - No permitir títulos vacíos o repetidos.
   - Lanzar errores si se intenta prestar un libro ya prestado o devolver uno no prestado.
4. **Polimorfismo:** implementar `__str__` en ambas clases para impresión uniforme.
5. **Persistencia (archivos):**
   - Elegir formato de texto (`|` como separador).
   - Implementar `a_fila()` y `desde_fila()` para serializar/deserializar.
   - Cargar al inicio; guardar al salir.
6. **Interfaz (CLI):** crear menú y flujo de control con `try/except` para mostrar mensajes claros.
7. **Pruebas manuales:**
   - Agregar libros, repetir títulos (debe fallar).
   - Prestar el mismo libro dos veces (debe fallar).
   - Devolver uno no prestado (debe fallar).
   - Guardar y volver a abrir para verificar persistencia.
8. **Documentación:** completar este `README.md` y comentar el código.
9. **Diagrama de clases:** incluir Mermaid (sección anterior).

---

## Ejemplos de errores manejados
- `RuntimeError`: intentar prestar un libro ya prestado / título duplicado.
- `KeyError`: eliminar o operar sobre un título inexistente.
- `ValueError`: título/autor vacíos, año no entero o no positivo, formato vacío.

---

⌨️con ❤️ por [Abraham Lillo](http://github.com/toffycaluga)