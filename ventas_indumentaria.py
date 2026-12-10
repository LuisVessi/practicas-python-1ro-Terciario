def clasificar_venta(unidades: int) -> str:
    """Clasifica una venta según la cantidad de unidades."""
    if unidades >= 10:
        return "MAYORISTA"
    return "MINORISTA"


def main() -> None:
    productos = ["remera", "pantalon", "medias", "campera"]
    recaudacion_por_producto = [0.0] * len(productos)
    total_unidades = 0
    ventas_mayor_millon = 0

    importe = float(input("Importe (0 para salir): "))

    while importe != 0:
        producto = input("Producto (remera, pantalon, medias, campera): ").strip().lower()

        if producto not in productos:
            print("Producto no válido. Ingresá uno de la lista.")
            importe = float(input("\nImporte (0 para salir): "))
            continue

        unidades = int(input("Unidades: "))
        tipo_venta = clasificar_venta(unidades)
        print("Tipo de venta:", tipo_venta)

        indice = productos.index(producto)
        recaudacion_por_producto[indice] += importe
        total_unidades += unidades

        if importe > 1_000_000:
            ventas_mayor_millon += 1

        importe = float(input("\nImporte (0 para salir): "))

    print("\n--- RESULTADOS ---")
    print("1. Total recaudado por producto:")
    i = 0
    while i < len(productos):
        print(f"   - {productos[i]}: ${recaudacion_por_producto[i]:.2f}")
        i += 1

    print(f"2. Total de unidades vendidas: {total_unidades}")
    print(f"3. Ventas mayores a $1.000.000: {ventas_mayor_millon}")

    mayor_recaudacion = recaudacion_por_producto[0]
    posicion_mayor = 0
    i = 1
    while i < len(recaudacion_por_producto):
        if recaudacion_por_producto[i] > mayor_recaudacion:
            mayor_recaudacion = recaudacion_por_producto[i]
            posicion_mayor = i
        i += 1

    print(
        f"4. Mayor recaudación: {productos[posicion_mayor]} "
        f"(${mayor_recaudacion:.2f})"
    )


if __name__ == "__main__":
    main()