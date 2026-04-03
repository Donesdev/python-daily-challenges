import csv
import os
from datetime import datetime as datetime

def get_number(prompt):
    while True:
        s = input(prompt).strip()
        cleaned = ''.join(ch for ch in s if ch.isdigit() or ch in '-.')
        if cleaned in ("", "-",".",".-"):
            print("Por favor escriba un numero valido (e.j 12, 12.50)")
            continue
        try:
            return float(cleaned)
        except ValueError:
            print("Numero Invalido. Intenta otra vez.")

def menu():
    print( """
          1.Agregar Compra
          2.Agregar Venta
          3.Ver Resumen
          4.Salir
          """)
    while True:
        choice = input("Elige un numero: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= 4:
            return int(choice)
        print("Opcion invalida. Elige 1, 2, 3 o 4.")

def next_compra_id():
    if not os.path.exists("compras.csv"):
        return ("C0001")
    with open("compras.csv", "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        count = sum( 1 for _ in reader )
    return f"C{count+1:04d}"

def guardar_compra(compra_id, fecha, producto, costo, shipping, total):
    existe = os.path.exists("compras.csv") and os.path.getsize("compras.csv") > 0
    with open("compras.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not existe:
            writer.writerow(["compra_id","fecha_compra", "producto", "costo", "shipping", "total"])
        writer.writerow([
            compra_id,
            fecha,
            producto,
            f"{costo:.2f}",
            f"{shipping:.2f}",
            f"{total:.2f}"])

def agregar_compra():
    compra_id = next_compra_id()
    producto = input("Que producto compraste?: ").strip()
    costo = get_number("Cuanto pagaste por el producto ?: ")
    shipping = get_number("Cuanto pagaste por el envio/shipping?: ")

    total = costo + shipping
    fecha = datetime.now().strftime("%Y-%m-%d")
    venderloEn = total * 2
    print(f"La meta es vender el producto en ${venderloEn} dolares.")

    guardar_compra(compra_id, fecha, producto, costo, shipping, total)

    print(f"\n Compra guardada {producto} con ID {compra_id}: {producto}")
    print(f" Costo: ${costo:.2f}")
    print(f" Shipping: ${shipping:.2f}")
    print(f" Total: ${total:.2f}")

    siVendiste = input("Vendiste el producto , contesta con un Si o No?: ")
    if siVendiste == "no":
        print("Ok, queda pendiente por vender el producto.")
        return
    else:
        print("Ve al menu principal y seleciona Agregar Venta.")

def cargar_compra():
    if not os.path.exists("compras.csv") or os.path.getsize("compras.csv") == 0:
        return []
    with open("compras.csv", "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return [row for row in reader if row and row.get("compra_id")]
def cargar_ventas_id():
    if not os.path.exists("ventas.csv") or os.path.getsize("ventas.csv") == 0:
        return set()
    with open("ventas.csv", "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        ids = set()
        for row in reader:
            cid = (row.get("compra_id") or "").strip().lower()
            ids.add(cid.strip().upper())
            if cid:
                ids.add(cid)
        return ids
        

    
def guardar_venta(compra_id, fecha_venta, vendido):
    compra_id = compra_id.strip().upper()
    existe = os.path.exists("ventas.csv")
    with open("ventas.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not existe:
            writer.writerow(["compra_id", "fecha_venta", "vendido"])
        writer.writerow([compra_id, fecha_venta, f"{vendido:.2f}"])
    

def agregar_venta():
    compras = cargar_compra()
    vendidos_ids = cargar_ventas_id()
    disponibles = [c for c in compras if c["compra_id"] not in vendidos_ids]
    if not disponibles:
        print("No hay compras pendientes para vender.\n")
        return
    
    print("\nCompras pendientes: ")
    for c in disponibles:
        print(f'{c["compra_id"]} - {c["producto"]} (Total ${float(c["total"]):.2f})')
    compra_id = input("\nEscribe numero ID del producto que vendiste (ej: C0001): ").strip().upper()

    compra = next((c for c in disponibles if c["compra_id"] == compra_id), None)
    if not compra:
        print("ID invalido o ya vendido.\n")
    total = float(compra["total"])
    venderloEn = total * 2
    vendido = get_number("En cuanto vendiste el producto?: ")
    ganancia = vendido - total

    if vendido > venderloEn:
        extra = vendido - venderloEn
        print(f"Felicidadez tines una ganacia de ${ganancia:.2f}. Que son ${extra:.2f} mas de la meta esperada.")
    elif vendido < total:
        perdida = total - vendido
        print(f"Tienes un perdida de -${perdida:.2f} dolares.")
    elif vendido == venderloEn:
        print("Perfecto, lo vendiste al precio acordado.")
    else:
        faltante = venderloEn - vendido
        print(f"Tines una ganacia de ${ganancia:.2f} pero te falto ${faltante} para llegar a la meta")

    fecha_venta = datetime.now().strftime("%Y-%m-%d")
    vendidos_norm = {v.strip().upper() for v in vendidos_ids}
    pendientes = [c for c in compras if c["compra_id"].strip().upper() not in vendidos_norm]
    guardar_venta(compra_id, fecha_venta, vendido)
    print(" Venta guardada.\n")

def ver_resumen():
    compras = cargar_compra()
    vendidos_ids = cargar_ventas_id()
    vendidos_norm = {v.strip().upper() for v in vendidos_ids}
    
    pendientes = []
    for c in compras:
        cid = (c.get("compra_id") or "").strip().upper()
        if cid and cid not in vendidos_norm:
            pendientes.append(c)
    print("\nRESUMEN")
    print(f"Compras: {len(compras)} | Pendientes: {len(pendientes)}")

    print("\nPendientes por vender:")
    for c in pendientes:
        print(f"- {c['compra_id']}: {c['producto']} (Total ${float(c['total']):.2f})")


def main():
    while True:
        eleccion = menu()
        if eleccion == 1:
            agregar_compra()
        elif eleccion == 2:
            agregar_venta()
        elif eleccion == 3:
            ver_resumen()
        else:
            print(" Saliendo del programa.")
            quit()
main()