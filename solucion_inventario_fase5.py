def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Calcula cuántas unidades hacen falta para alcanzar el mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reporte(inventario):
    print("REPORTE DE REABASTECIMIENTO")
    print("-" * 60)

    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad = calcular_cantidad_a_pedir(
            stock_actual, stock_minimo
        )

        print(
            f"{codigo} | {nombre} | "
            f"Stock: {stock_actual} | "
            f"Mínimo: {stock_minimo} | "
            f"Solicitar: {cantidad}"
        )


def main():
    # Cada fila contiene: código, nombre, stock actual y stock mínimo.
    inventario = [
        ["A-101", "Cuaderno", 12, 10],
        ["A-102", "Lápiz", 4, 15],
        ["A-103", "Borrador", 8, 8],
        ["A-104", "Regla", 2, 9],
        ["A-105", "Marcador", 18, 12],
        ["A-106", "Carpeta", 6, 14],
        ["A-107", "Tijeras", 5, 5],
    ]

    mostrar_reporte(inventario)


if __name__ == "__main__":
    main()