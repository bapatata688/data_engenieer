import csv
import json


def combinar_clientes(ruta_csv, ruta_json):
    with open(ruta_json, "r", encoding="utf-8") as archivo_json:
        lista_proveedores = json.load(archivo_json)

    mapeo_proveedores = {
        str(proveedor.get("id_producto", "")).strip(): proveedor
        for proveedor in lista_proveedores
    }

    productos_finales = []

    with open(ruta_csv, "r", encoding="utf-8") as archivo_csv:
        lector_csv = csv.DictReader(archivo_csv)
        for fila in lector_csv:
            datos_limpios = {
                columna.strip(): valor.strip().replace('"', "")
                for columna, valor in fila.items()
            }

            id_producto = datos_limpios["id_producto"]
            detalles_proveedor = mapeo_proveedores.get(id_producto, {})

            producto_unificado = {
                "id_producto": int(float(id_producto)),
                "producto": datos_limpios["producto"],
                "precio": float(datos_limpios["precio"]),
                "cantidad": int(float(datos_limpios["cantidad"])),
                **{
                    clave: (valor.strip() if isinstance(valor, str) else valor)
                    for clave, valor in detalles_proveedor.items()
                },
            }

            producto_unificado.pop("id_producto", None)
            productos_finales.append(producto_unificado)

    return productos_finales


productos_csv = "/home/fred/data_engenieer/day4/productos.csv"
proovedores_json = "/home/fred/data_engenieer/day4/proveedores.json"
ruta_out = "/home/fred/data_engenieer/day4/productos_combinados.json"

clientes = combinar_clientes(productos_csv, proovedores_json)

with open(ruta_out, "w", encoding="utf-8") as archivo_salida:
    json.dump(clientes, archivo_salida, indent=4, ensure_ascii=False)

print(f"finalizado. se combinaron {len(clientes)} registros.")
