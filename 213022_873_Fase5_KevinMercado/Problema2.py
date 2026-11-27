# Problema 2: Promoción en menú de restaurante - FASE 5 
# Jhon Kevin Mercado Puerta
# Grupo: 213022_873 - Ingenieria de Sistemas
# UNAD José Acevedo y Gómez

descuento = 0.15
categoria_objetivo = "Plato Fuerte"
umbral_precio = 24000

def calcular_precio_final(
    precio_base: float,
    categoria: str,
    categoria_objetivo: str = categoria_objetivo,
    umbral: float = umbral_precio,
    descuento: float = descuento,
) -> float:
    """
    Calcular el precio final de un producto.
    Aplica el 15% del descuento si el producto pertenece a la categoria objetivo
    y su precio base es mayor al umbral definido.
    """

    es_categoria_objetivo = categoria.strip().lower() == categoria_objetivo.strip().lower()
    supera_umbral = precio_base > umbral

    if es_categoria_objetivo and supera_umbral:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base

    return precio_final

def procesar_menu(menu: list) -> None:

    """Recorrer la matriz del menú y muestra el nombre del producto, su precio base y el precio final calculado."""
    print("=" * 70)
    print(f"Menú del Restaurante con promoción ({descuento * 100:.0f}% en '{categoria_objetivo}' > {umbral_precio})")
    print("=" * 70)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(precio_base, categoria)

        print(f"producto: {nombre}, precio base: ${precio_base}, precio final: ${precio_final}")

    print("-" * 70)

def main() -> None:
    # Matriz: [nombre, categoria, precio_base]
    menu = [
        ["Arroz con Pollo", "Plato Fuerte", 23000],
        ["Pasta carbonara", "Plato Fuerte", 38000],
        ["Bandeja Paisa", "Plato Fuerte", 25000],
        ["Pastel 3 leches", "Postre", 11000],
        ["Coca cola 750ml", "Bebida", 9000],
        ["Limonada natural", "Bebida", 7500],
    ]

    procesar_menu(menu)

if __name__ == "__main__":
    main()