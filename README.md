# Registro y análisis de ventas (Indumentaria)

Script en Python desarrollado como práctica de lógica y programación en el 1.º año de la Tecnicatura en Desarrollo de Software. Permite cargar ventas de indumentaria hasta ingresar importe `0` y mostrar un resumen con métricas clave.

## ¿Qué hace el programa?
- Solicita el **importe** de cada venta (finaliza al ingresar `0`).
- Pide el **producto** (`remera`, `pantalon`, `medias`, `campera`) y valida que exista en la lista disponible.
- Solicita la **cantidad de unidades** y clasifica la venta mediante una función (`MAYORISTA` o `MINORISTA`).
- Acumula la recaudación por producto, el total de unidades vendidas y la cantidad de ventas superiores a `$1.000.000`.
- Al finalizar la carga, muestra un reporte con el desglose por producto, totales y el producto con mayor recaudación.

## Conceptos practicados
- Estructuras condicionales (`if` / `elif` / `else`) y validación de entradas.
- Bucles `while` con condición de corte y recorrido por índices.
- Listas paralelas y búsqueda del valor máximo con su posición.
- Definición y llamado de funciones.

## Cómo ejecutarlo
Asegurate de tener **Python 3** instalado y ejecutá desde la terminal:

```bash
python ventas_indumentaria.py
