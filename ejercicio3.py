# ==============================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación - Fase 5 (Evaluación Final POA)
# Estudiante: Juan Carlos Granda Muñoz
# Grupo: 213022_587
# Tutora: Yaditza Suarez De La Cruz
# Programa: Ingeniería Electrónica
# CEAD/CCAV: Pasto, Nariño
# Problema 3: Cálculo de reabastecimiento de inventario mediante matrices
# ==============================================================================


def llenar_inventario(cantidad_articulos: int = 5) -> list:
    """Solicita por consola los datos de cada artículo y arma la matriz."""
    matriz = []
    for i in range(cantidad_articulos):
        print(f"\n--- Artículo {i + 1} ---")
        codigo = input("Código del artículo: ")
        nombre = input("Nombre del artículo: ")
        stock_actual = int(input("Stock actual: "))
        stock_minimo = int(input("Stock mínimo requerido: "))
        matriz.append([codigo, nombre, stock_actual, stock_minimo])
    return matriz


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """Calcula cuánto pedir si el stock actual es menor al mínimo requerido."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_lista_reabastecimiento(matriz_inventario: list) -> list:
    """Devuelve una lista con [nombre_articulo, cantidad_a_pedir]."""
    lista_pedidos = []
    for fila in matriz_inventario:
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        lista_pedidos.append([nombre, cantidad])
    return lista_pedidos


if __name__ == "__main__":
    inventario = llenar_inventario(5)
    pedidos = generar_lista_reabastecimiento(inventario)

    print("\n=== Lista de reabastecimiento ===")
    for nombre, cantidad in pedidos:
        print(f"- {nombre}: {cantidad}")