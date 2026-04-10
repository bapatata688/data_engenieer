import csv
import json


def combinar_clientes(csv_file, json_file):
    with open(json_file, "r", encoding="utf-8") as f:
        datos_json = json.load(f)

    dict_proveedores = {str(p.get("id_producto", "")).strip(): p for p in datos_json}

    clientes_combinados = []

    with open(csv_file, "r", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            fila = {k.strip(): v.strip().replace('"', "") for k, v in fila.items()}

            id_prod = fila["id_producto"]
            info_extra = dict_proveedores.get(id_prod, {})

            cliente_completo = {
                "id_cliente": int(float(id_prod)),
                "producto": fila["producto"],
                "precio": float(fila["precio"]),
                "cantidad": int(float(fila["cantidad"])),
                **{
                    k: (v.strip() if isinstance(v, str) else v)
                    for k, v in info_extra.items()
                },
            }

            cliente_completo.pop("id_producto", None)
            clientes_combinados.append(cliente_completo)

    return clientes_combinados


ruta_csv = "/home/fred/dataengineering/Dia_4/productos.csv"
ruta_json = "/home/fred/dataengineering/Dia_4/proveedores.json"
ruta_out = "/home/fred/dataengineering/Dia_4/productos_combinados.json"

clientes = combinar_clientes(ruta_csv, ruta_json)

with open(ruta_out, "w", encoding="utf-8") as f:
    json.dump(clientes, f, indent=4, ensure_ascii=False)

print(f"Finalizado. Se combinaron {len(clientes)} registros.")
