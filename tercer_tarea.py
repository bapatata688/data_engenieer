def validar_precio(precio: float):
    if precio < 0:
        raise ValueError("el precio no puede ser negativo")


def validar_stock(stock):
    if not isinstance(stock, int):
        raise TypeError("el stock debe ser un numero entero")
    if stock < 0:
        raise ValueError("el stock no puede ser negativo")


def registrar_producto(nombre: str, precio: float, stock: int):
    try:
        validar_precio(precio)
        validar_stock(stock)
        return {"nombre": nombre, "precio": precio, "stock": stock}
    except (ValueError, TypeError) as error:
        print("error al registrar el producto:", error)
        return None


laptop = registrar_producto("laptop", 1100, 12)
pc = registrar_producto("pc", 1500, 10)
error = registrar_producto("error", -100, 1)
error2 = registrar_producto("error 2", 100, -1)
gbm = registrar_producto("GBM", 100.0, 1)
inventario = [laptop, pc, gbm]


def mostrar_inventario(inventario):
    for producto in inventario:
        print(f"Nombre: {producto['nombre']}")
        print(f"Precio: {producto['precio']}")
        print(f"Stock: {producto['stock']}")


mostrar_inventario(inventario)
