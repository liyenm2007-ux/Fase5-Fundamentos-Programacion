# Nombre del estudiante: Liyen Nicole Melo Alpala
# Documento de identidad: 1097394074
# Grupo:  213022_2204
# Programa: Ingeniería en inteligencia artificial y ciencia de datos
# Código fuente: autoría propia
# Fase 5 - Evaluación Final POA
# Problema 3: Control de inventario y reabastecimiento

inventario = [
    ["A001", "Cuadernos", 12, 20],
    ["A002", "Lapiceros", 35, 25],
    ["A003", "Carpetas", 8, 15],
    ["A004", "Borradores", 18, 18],
    ["A005", "Marcadores", 5, 12]
]

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        cantidad_a_pedir = 0
    return cantidad_a_pedir

def mostrar_reporte(matriz_inventario):
    print("\n" + "=" * 82)
    print("           REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 82)
    print(
        f"{'CODIGO':<10}"
        f"{'ARTICULO':<18}"
        f"{'STOCK ACTUAL':>15}"
        f"{'STOCK MINIMO':>15}"
        f"{'CANTIDAD A PEDIR':>20}"
    )
    print("-" * 82)

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_a_pedir = calcular_cantidad_a_pedir(
            stock_actual, stock_minimo
        )

        print(
            f"{codigo:<10}"
            f"{nombre:<18}"
            f"{stock_actual:>15}"
            f"{stock_minimo:>15}"
            f"{cantidad_a_pedir:>20}"
        )

    print("-" * 82)
    print("Reporte generado correctamente.")
    print("=" * 82)

def main():
    mostrar_reporte(inventario)

if __name__ == "__main__":
    main()
input("\nPresiona ENTER para cerrar...")
