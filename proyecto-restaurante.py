# 1. Matriz: Crear una matriz con al menos 6 productos de diversas categorías
# Formato: [Nombre del Producto, Categoría, Precio Base]
menu = [
    ["Hamburguesa Doble", "Plato Principal", 35000],
    ["Pizza Pepperoni", "Plato Principal", 28000],
    ["Ensalada César", "Entrada", 18000],
    ["Sopa de Champiñones", "Entrada", 15000],
    ["Brownie con Helado", "Postre", 12000],
    ["Tiramisú", "Postre", 16000],
    ["Limonada Cerezada", "Bebida", 8000]
]

# 2. Módulos y Lógica de Negocio: Función para calcular el precio final
def calcular_precio_final(precio_base, categoria_producto, categoria_objetivo, umbral_precio):
    """
    Aplica un 15% de descuento si el producto pertenece a la categoría objetivo
    y su precio base supera el umbral. De lo contrario, mantiene el precio base.
    """
    if categoria_producto == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        return precio_base - descuento
    else:
        return precio_base

# Parámetros de la promoción actual
categoria_promocion = "Plato Principal"
umbral_minimo = 30000

print(f"--- PROMOCIÓN ACTIVA ---")
print(f"15% de descuento en la categoría '{categoria_promocion}' para productos mayores a ${umbral_minimo}\n")

# 3. Salida: Mostrar cada producto, su precio base y el precio final
print(f"{'Producto':<22} | {'Categoría':<15} | {'Precio Base':<12} | {'Precio Final'}")
print("-" * 70)

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    # Llamado al módulo/función
    precio_final = calcular_precio_final(precio_base, categoria, categoria_promocion, umbral_minimo)
    
    # Imprimir los resultados con un formato de tabla
    print(f"{nombre:<22} | {categoria:<15} | ${precio_base:<11.2f} | ${precio_final:.2f}")