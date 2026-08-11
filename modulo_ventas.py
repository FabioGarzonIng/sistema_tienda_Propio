# 1. LISTA DE IMPORTACIONES (Traemos la función del archivo externo interfaz_banco)
from interfaz_banco import procesar_pago

# 2. IMPLEMENTACIÓN (Definiciones y diseño propio de este módulo)
PRECIOS = {
    "consola": 400,
    "juego": 60,
    "control": 50
}

def realizar_pedido(articulo, cantidad):
    print(f"📦 [Tienda] Procesando pedido de: {cantidad}x {articulo}...")
    
    if articulo in PRECIOS:
        # Calcular el costo total usando datos propios
        total = PRECIOS[articulo] * cantidad
        print(f"🛒 [Tienda] Total de la compra: ${total} USD.")
        
        # 3. REFERENCIA EXTERNA (Llamamos a la función definida fuera de este módulo)
        procesar_pago(total)
        
        print("✅ [Tienda] ¡Pedido completado con éxito!")
    else:
        print("❌ [Tienda] Error: El artículo no está disponible.")

# =========================================================
# EJECUCIÓN DEL PROGRAMA
# =========================================================
if __name__ == "__main__":
    print("--- INICIANDO SIMULACIÓN DE TIENDA ---\n")
    
    # Intento de compra exitoso (El producto existe)
    realizar_pedido("consola", 2)
    
    # Intento de compra con error (El producto NO existe)
    realizar_pedido("teclado", 1)