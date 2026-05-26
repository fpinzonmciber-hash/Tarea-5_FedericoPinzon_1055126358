#----- Constantes

IVA = 0.19
IVA_REDUCIDO = 0.05
EXENTO = 0.0

rebastecer=[]
ventas_registradas = []

inventario = {
    "001": {
        "nombre": "Arroz Diana 1kg",
        "valor": 6400,
        "stock_actual": 25,
        "stock_minimo": 10,
        "categoria": "Alimentos",
        "iva": IVA,
    },
    "002": {
        "nombre": "Aceite Girasol 900ml",
        "valor": 14500,
        "stock_actual": 6,
        "stock_minimo": 8,
        "categoria": "Alimentos",
        "iva": IVA,
    },
    "003": {
        "nombre": "Pan francés 6 unidades",
        "valor": 3800,
        "stock_actual": 15,
        "stock_minimo": 5,
        "categoria": "Panadería",
        "iva": EXENTO,
    },
    "004": {
        "nombre": "Leche UHT 1L",
        "valor": 5600,
        "stock_actual": 20,
        "stock_minimo": 7,
        "categoria": "Lácteos",
        "iva": IVA,
    },
    "005": {
        "nombre": "Papel Higiénico 4 rollos",
        "valor": 9800,
        "stock_actual": 12,
        "stock_minimo": 5,
        "categoria": "Aseo",
        "iva": IVA_REDUCIDO,
    },
    "006": {
        "nombre": "Cerveza 330ml",
        "valor": 3700,
        "stock_actual": 4,
        "stock_minimo": 6,
        "categoria": "Bebidas",
        "iva": IVA,
    },
    "007": {
        "nombre": "Detergente líquido 1L",
        "valor": 14200,
        "stock_actual": 14,
        "stock_minimo": 6,
        "categoria": "Aseo",
        "iva": IVA,
    },
    "008": {
        "nombre": "Jugo Hit 1.5L",
        "valor": 8200,
        "stock_actual": 22,
        "stock_minimo": 7,
        "categoria": "Bebidas",
        "iva": IVA,
    },
    "009": {
        "nombre": "Huevos x12",
        "valor": 12500,
        "stock_actual": 3,
        "stock_minimo": 6,
        "categoria": "Alimentos",
        "iva": EXENTO,
    },
    "010": {
        "nombre": "Queso doble crema 200g",
        "valor": 10700,
        "stock_actual": 10,
        "stock_minimo": 4,
        "categoria": "Lácteos",
        "iva": IVA,
    },
    "011": {
        "nombre": "Galletas Festival 120g",
        "valor": 4300,
        "stock_actual": 28,
        "stock_minimo": 10,
        "categoria": "Alimentos",
        "iva": IVA,
    },
}

def obtener_productos_por_categoria(categoria_busqueda):
    resultados = []
    categoria_lower = categoria_busqueda.strip().lower()
    for codigo, datos in inventario.items():
        if datos["categoria"].strip().lower() == categoria_lower:
            resultados.append((codigo, datos))
    return resultados


def mostrar_producto(codigo, datos):
    print(f"Código: {codigo} | Nombre: {datos['nombre']} | Valor: {datos['valor']} COP | Stock: {datos['stock_actual']} | IVA: {int(datos['iva'] * 100)}%\n")


def crear_item_venta(codigo):
    datos = inventario[codigo]
    print("Producto seleccionado:\n")
    print(f"{'========================================================================================'}\n") 
    mostrar_producto(codigo, datos)
    print(f"{'========================================================================================'}\n") 
    while True:
        cantidad_input = input("Ingrese la cantidad a vender (o 'q' para cancelar este producto): ").strip()
        if cantidad_input.lower() == 'q':
            return None
        try:
            cantidad = int(cantidad_input)
        except ValueError:
            print("\nCantidad inválida. Debe ser un número entero.")
            continue
        if cantidad <= 0:
            print("\nLa cantidad debe ser mayor que cero.")
            continue
        if cantidad > datos["stock_actual"]:
            print("\nNo hay suficiente stock para esa cantidad.")
            continue
        subtotal = datos["valor"] * cantidad
        iva_valor = subtotal * datos["iva"]
        total = subtotal + iva_valor
        return {
            "codigo": codigo,
            "nombre": datos["nombre"],
            "cantidad": cantidad,
            "valor_unitario": datos["valor"],
            "subtotal": subtotal,
            "iva": datos["iva"],
            "iva_valor": iva_valor,
            "total": total,
            "categoria": datos["categoria"]
        }


def vender():
    print(""" 
  _   __            __       
 | | / /__ ___  ___/ /__ ____
 | |/ / -_) _ \/ _  / -_) __/
 |___/\__/_//_/\_,_/\__/_/   
                             
          """)
    carrito = []

    while True:

        seleccion = input("Ingrese el código del producto o su categoría (o 'q' para regresar): ").strip()
        if seleccion.lower() == 'q':
            if carrito:
                confirmar = input("Hay artículos en el carrito. ¿Desea cancelar la venta y regresar? (s/n): ").strip().lower()
                if confirmar in ["s", "si", "y", "yes"]:
                    print("Venta cancelada. Regresando al menú principal...")
                    return
                else:
                    print("Continuando con la venta...")
                    continue
            else:
                break
        if not seleccion:
            print("No se ingresó ningún valor. Intente de nuevo.")
            continue

        codigo_elegido = None
        if seleccion in inventario:
            codigo_elegido = seleccion
        else:
            productos_categoria = obtener_productos_por_categoria(seleccion)
            if productos_categoria:
                print(f"Productos en la categoría '{seleccion}':\n")
                print(f"{'================================================'}\n") 
                for codigo, datos in productos_categoria:
                    mostrar_producto(codigo, datos)
                    
                print(f"\n================================================\n") 
                codigo_elegido = input("Ingrese el código del producto que desea vender (o 'q' para regresar): ").strip()
                if codigo_elegido.lower() == 'q':
                    continue
                if codigo_elegido not in inventario:
                    print("Código no válido. No se realizó la selección.")
                    continue
            else:
                print("No se encontró ningún producto con ese código o categoría.")
                continue

        item = crear_item_venta(codigo_elegido)
        if item is None:
            print("No se agregó ningún producto al carrito.")
            continue

        carrito.append(item)
        print(f"\nProducto agregado al carrito: {item['cantidad']} x {item['nombre']}\n")

        while True:
            agregar = input("¿Desea agregar otro producto a la venta? (s/n): ").strip().lower()
            if agregar in ["s", "si", "y", "yes"]:
                
                print("\nResumen actual del carrito:\n")
                print(f"\n================================================") 
                total_provisional = 0
                for it in carrito:
                    print(f"\n- {it['cantidad']} x {it['nombre']} - {int(it['total']):,} COP")
                    total_provisional += it['total']
                print(f"\nTotal provisional: {int(total_provisional):,} COP\n")
                print(f"================================================\n") 
                break
            elif agregar in ["n", "no", "q"]:
                
                break
            else:
                print("Opción no válida. Responda 's' o 'n'.")

        if agregar in ["n", "no", "q"]:
            break

       

    if not carrito:
        print("No se registraron ventas.")
        return

    total_venta = 0
    print("\nResumen de venta:")
    for item in carrito:
        datos = inventario[item["codigo"]]
        datos["stock_actual"] -= item["cantidad"]
        ventas_registradas.append(item)
        print(f"{item['cantidad']} x {item['nombre']} - Total: {item['total']} COP")
        total_venta += item["total"]

    print(f"Venta finalizada. Total acumulado: {total_venta} COP")


def procesar_reabastecimiento(codigo):
    datos = inventario[codigo]
    print("\nProducto seleccionado:")
    mostrar_producto(codigo, datos)
    try:
        cantidad_input = input("Ingrese la cantidad a reabastecerse (o 'q' para regresar): ").strip()
        if cantidad_input.lower() == 'q':
            return False
        cantidad = int(cantidad_input)
    except ValueError:
        print("Cantidad inválida. Debe ser un número entero.")
        return False
    if cantidad <= 0:
        print("La cantidad debe ser mayor que cero.")
        return False
    datos["stock_actual"] += cantidad
    print(f"Reabastecimiento realizado: +{cantidad} unidades")
    print(f"Stock anterior: {datos['stock_actual'] - cantidad}")
    print(f"Stock actual: {datos['stock_actual']}")
    return True


def controlar_inventario():
     print("\n")
     print("=" * 60)
     print("CONTROL DE INVENTARIO".center(60))
     print("=" * 60)
    
     while True:
        seleccion = input("Ingrese el código del producto o su categoría (o 'q' para regresar): ").strip()
        if seleccion.lower() == 'q':
            print("Regresando al menú anterior...")
            break
        if not seleccion:
            print("No se ingresó ningún valor. Intente de nuevo.")
            continue

        if seleccion in inventario:
            procesar_reabastecimiento(seleccion)
        else:
            productos_categoria = obtener_productos_por_categoria(seleccion)
            if productos_categoria:
                print(f"Productos en la categoría '{seleccion}':")
                for codigo, datos in productos_categoria:
                    mostrar_producto(codigo, datos)
                codigo_elegido = input("Ingrese el código del producto a reabastecer: ").strip()
                if codigo_elegido in inventario:
                    procesar_reabastecimiento(codigo_elegido)
                else:
                    print("Código no válido. No se realizó el reabastecimiento.")
            else:
                print("No se encontró ningún producto con ese código o categoría.")

        otra = input("¿Desea reabastecer otro producto? (s/n): ").strip().lower()
        if otra not in ["s", "si", "y", "yes"]:
            break
        

     print("Control de inventario finalizado.")


def mostrar_inventario():
    print("=" * 150)
    print("INVENTARIO DEL SUPERMERCADO".center(150))
    print("=" * 150)
    print(f"{'CÓDIGO':<8} {'NOMBRE':<30} {'VALOR':<12} {'STOCK ACTUAL':<15} {'STOCK MÍNIMO':<15} {'CATEGORÍA':<15} {'IVA':<8}")
    print("-" * 150)
    
    for codigo, datos in inventario.items():
        valor_str = f"{datos['valor']:,} COP"
        iva_str = f"{int(datos['iva'] * 100)}%"
        print(f"{codigo:<8} {datos['nombre']:<30} {valor_str:<12} {datos['stock_actual']:<15} {datos['stock_minimo']:<15} {datos['categoria']:<15} {iva_str:<8}")
    
    print("=" * 150)
    print(f"Total de productos en inventario: {len(inventario)}")
    print()
    input("Presione Enter para regresar: ")


def mostrar_estadisticas_ventas():
    print("\n")
    print("=" * 60)
    print("ESTADISTICAS DE VENTAS".center(60))
    print("=" * 60)
    
    if not ventas_registradas:
        print("No hay ventas registradas.")
        print()
        input("Presione Enter para regresar: ")
        return
    
    total_ventas = len(ventas_registradas)
    total_ingresos = sum(venta["total"] for venta in ventas_registradas)
    total_iva = sum(venta["iva_valor"] for venta in ventas_registradas)
    
    print(f"\nTotal de ventas: {total_ventas}")
    print(f"Total IVA: {int(total_iva):,} COP")
    print(f"Ingresos totales: {int(total_ingresos):,} COP")
    
    print("\n" + "=" * 60)
    input("Presione Enter para regresar: ")
    print()


def verificar_stock_minimo():
    print("=" * 100)
    print("TABLA DE PEDIDOS - PRODUCTOS CON STOCK BAJO".center(100))
    print("=" * 100)
    
    productos_bajo_stock = []
    for codigo, datos in inventario.items():
        if datos["stock_actual"] < datos["stock_minimo"]:
            cantidad_faltante = datos["stock_minimo"] - datos["stock_actual"]
            productos_bajo_stock.append((codigo, datos, cantidad_faltante))
    
    if not productos_bajo_stock:
        print("Todos los productos tienen stock adecuado.")
        print()
        input("Presione Enter para regresar: ")
        return
    
    print(f"\n{'CÓDIGO':<8} {'NOMBRE':<30} {'STOCK ACTUAL':<15} {'STOCK MÍNIMO':<15} {'CANTIDAD A PEDIR':<20}")
    print("-" * 100)
    
    for codigo, datos, cantidad_faltante in productos_bajo_stock:
        print(f"{codigo:<8} {datos['nombre']:<30} {datos['stock_actual']:<15} {datos['stock_minimo']:<15} {cantidad_faltante:<20}")
    
    print("=" * 100)
    print(f"Total de productos a pedir: {len(productos_bajo_stock)}")
    print()
    input("Presione Enter para regresar: ")


def agregar_producto():
    print("=" * 60)
    print("AGREGAR NUEVO PRODUCTO AL INVENTARIO".center(60))
    print("=" * 60)
    print("(Escriba 'q' en cualquier momento para cancelar)")
    
    codigo = input("\nIngrese el código del producto (o 'q' para salir): ").strip()
    if codigo.lower() == 'q':
        return
    if codigo in inventario:
        print("El código ya existe en el inventario.")
        return
    
    nombre = input("Ingrese el nombre del producto (o 'q' para salir): ").strip()
    if nombre.lower() == 'q':
        return
    if not nombre:
        print("El nombre no puede estar vacío.")
        return
    
    try:
        valor_input = input("Ingrese el valor unitario en COP (o 'q' para salir): ").strip()
        if valor_input.lower() == 'q':
            return
        valor = int(valor_input)
        if valor <= 0:
            print("El valor debe ser mayor que cero.")
            return
    except ValueError:
        print("Valor inválido. Debe ser un número entero.")
        return
    
    try:
        stock_actual_input = input("Ingrese el stock actual (o 'q' para salir): ").strip()
        if stock_actual_input.lower() == 'q':
            return
        stock_actual = int(stock_actual_input)
        if stock_actual < 0:
            print("El stock no puede ser negativo.")
            return
    except ValueError:
        print("Stock inválido. Debe ser un número entero.")
        return
    
    try:
        stock_minimo_input = input("Ingrese el stock mínimo (o 'q' para salir): ").strip()
        if stock_minimo_input.lower() == 'q':
            return
        stock_minimo = int(stock_minimo_input)
        if stock_minimo < 0:
            print("El stock mínimo no puede ser negativo.")
            return
    except ValueError:
        print("Stock mínimo inválido. Debe ser un número entero.")
        return
    
    categoria = input("Ingrese la categoría del producto (o 'q' para salir): ").strip()
    if categoria.lower() == 'q':
        return
    if not categoria:
        print("La categoría no puede estar vacía.")
        return
    
    print("\nSeleccione el tipo de IVA:")
    print("1. IVA estándar (19%)")
    print("2. IVA reducido (5%)")
    print("3. Exento (0%)")
    
    opcion_iva = input("Ingrese la opción (1/2/3): ").strip()
    
    if opcion_iva == "1":
        iva = IVA
        tipo_iva = "19%"
    elif opcion_iva == "2":
        iva = IVA_REDUCIDO
        tipo_iva = "5%"
    elif opcion_iva == "3":
        iva = EXENTO
        tipo_iva = "0%"
    else:
        print("Opción inválida.")
        return
    
    inventario[codigo] = {
        "nombre": nombre,
        "valor": valor,
        "stock_actual": stock_actual,
        "stock_minimo": stock_minimo,
        "categoria": categoria,
        "iva": iva
    }
    
    print(f"\nProducto agregado exitosamente:")
    print(f"Código: {codigo}")
    print(f"Nombre: {nombre}")
    print(f"Valor: {valor:,} COP")
    print(f"Stock actual: {stock_actual}")
    print(f"Stock mínimo: {stock_minimo}")
    print(f"Categoría: {categoria}")
    print(f"IVA: {tipo_iva}")
    print()

def menu_inventario():
    while True:
        print(""" 
         __  __ _____ _   _ _   _   ___                      _             _       
        |  \/  | ____| \ | | | | | |_ _|_ ____   _____ _ __ | |_ __ _ _ __(_) ___  
        | |\/| |  _| |  \| | | | |  | || '_ \ \ / / _ \ '_ \| __/ _` | '__| |/ _ \ 
        | |  | | |___| |\  | |_| |  | || | | \ V /  __/ | | | || (_| | |  | | (_) |
        |_|  |_|_____|_| \_|\___/  |___|_| |_|\_/ \___|_| |_|\__\__,_|_|  |_|\___/ 
                                                                            """)

        print(f"\n{'================ MENÚ INVENTARIO ================':^85}\n")
        print(f"{'1. Control de Inventario':^85}\n")
        print(f"{'2. Mostrar Inventario':^85}\n")
        print(f"{'3. Tabla de pedidos':^85}\n")
        print(f"{'4. Agregar producto al Inventario':^85}\n")
        print(f"{'================================================':^85}\n\n")  
        print(f"{'Q. Regresar al Menu anterior':^85}\n")
        opcion = input("Seleccione una opción: ").strip()

        if opcion.lower() == "q":
            print("Regresando al menú principal...")
            break
        elif opcion == "1":
            controlar_inventario()
        elif opcion == "2":
            mostrar_inventario()
        elif opcion == "3":
            verificar_stock_minimo()
        elif opcion == "4":
            agregar_producto()
        else:
            print("Opción inválida. Por favor seleccione una opción válida.")


def menu_principal():
    while True:
        print(""" 
  ____   ___  ____    ____                        __  __ _____                   _       
 |  _ \ / _ \/ ___|  / ___| _   _ _ __   ___ _ __|  \/  |___ / _ __ ___ __ _  __| | ___  
 | |_) | | | \___ \  \___ \| | | | '_ \ / _ \ '__| |\/| | |_ \| '__/ __/ _` |/ _` |/ _ \ 
 |  __/| |_| |___) |  ___) | |_| | |_) |  __/ |  | |  | |___) | | | (_| (_| | (_| | (_) |
 |_|    \___/|____/  |____/ \__,_| .__/ \___|_|  |_|  |_|____/|_|  \___\__,_|\__,_|\___/ 
                                 |_|                                                     
               """)
        print(f"\n{'================ MENÚ PRINCIPAL ================':^85}\n")
        print(f"{'1. Vender':^85}\n")
        print(f"{'2. Funciones de Inventario':^85}\n")
        print(f"{'3. Estadisticas de Venta':^85}\n\n")   
        print(f"{'================================================':^85}\n\n")   
        print(f"{'Q. Salir del Progama':^85}\n")       
        opcion = input("Seleccione una opción: ").strip()

        if opcion.lower() == "q":
            print("Saliendo del programa. ¡Hasta pronto!")
            break
        elif opcion == "1":
            vender()
        elif opcion == "2":
            menu_inventario()
        elif opcion == "3":
            mostrar_estadisticas_ventas()
        else:
            print("Opción inválida. Por favor seleccione una opción válida.")


if __name__ == "__main__":
    menu_principal()


