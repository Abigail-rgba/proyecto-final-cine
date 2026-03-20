from models import Producto, Usuario, Pelicula
print("---REGISTRO MANUAL DE INVENTARIO (10 OBJETOS)---")

p1 = Producto(1, "Palomitas Grandes", 85.0, "Snacks")
p2 = Producto(2, "Refresco medaino", 45.0, "Bebidas")
p3 = Producto(3, "Hot Dog", 60.0, "Comida")
p4 = Producto(4, "Nachos con Queso", 70.0, "Snacks")
p5 = Producto(5, "Chocolate Crunch", 35.0, "Dulces")
p6 = Producto(6, "Agua Ciel 600ml", 30.0, "Bebidas")
p7 = Producto(7, "Combo Pareja", 210, "Combos")
p8 = Producto(8, "Entradas 2D Adutlo", 80.0, "Boletos")
p9 = Producto(9, "Entrada 3D Niño", 65.0, "Boletos")
p10 = Producto(10, "Cubeta Promocional", 150.0, "Promos")

print(p1.mostrar_detalle())
print(p2.mostrar_detalle())
print(p3.mostrar_detalle())
print(p4.mostrar_detalle())
print(p5.mostrar_detalle())
print(p6.mostrar_detalle())
print(p7.mostrar_detalle())
print(p8.mostrar_detalle())
print(p9.mostrar_detalle())
print(p10.mostrar_detalle())

print("\n--VALIDACION DE DATOS FINALIZADA---")

print("\n>>> INICIANDO PROCESO DE RESERVA...")

#---10 USUARIOS PARA LA CLASE USUARIOS
user1 = Usuario("Carlos88", 150)
user2 = Usuario("Luis_H", 310)
user3 = Usuario("Diego70",30)
user4 = Usuario("Issac_Uri3", 500)
user5 = Usuario("IvamUribe21", 500)
user6 = Usuario("Tere_Rosa", 140)
user7 = Usuario("AnahiLe02", 250)
user8 = Usuario("Enrique_Q", 74)
user9 = Usuario("Uriel27", 60)
user10 = Usuario("Saul_Gamer", 350)

#---10 OBJETOS DE LA CLASE PECULIA---

pelicula1 = Pelicula("Dune: Part Two","166 min")
pelicula2 = Pelicula("Toy story 5","120 min")
pelicula3 = Pelicula("Intensamente 2", "130 min")
Pelicula4 = Pelicula("Kung Fu Pnada 4", "110 min")
pelicula5 = Pelicula("Pixeles", "90 min")
pelicula6 = Pelicula("Super Mario Glaaxy", "90 min")
pelicula7 = Pelicula("Michael Jackson", "110 min")
pelicula8 = Pelicula("Castillo Infinito", "120 min")
pelicula9 = Pelicula("El Diablo Viste a la Moda 2", "130 min")
pelicula10 = Pelicula("Spiderman Brand New Day", "130 min")

actual_cliente = user5
print(f"\n INICIANDO RESERVA PARA: {actual_cliente.nombre}--")
print(f"Puntos disponibles: {actual_cliente.puntos}")
print(pelicula7)
print("Sala 04 (IMAX)")
asientos_ocupados = ["A2"]

while True:
    entrada = input("\nSeleccione sus asientos(separados por coma): ")
    seleccion = [s.strip().upper() for s in entrada.split(",")]
    error = False
    print("[SISTEMA]: Verificando disponibilidad...")

    for entrada in seleccion:
        if entrada in asientos_ocupados:
            print(f"[ERROR]: El asiento {entrada} ya esta ocupado para la reserva #882.")
            print("[SISTEMA]: Por favor, seleccione asientos disponibles.")
            error = True
            break
    if error:
         continue
    
    if not error and entrada.strip() !="":
            print(f"[OK]: Asientos {','. join(seleccion )} bloqueos con exito.")
            break

monto_base = 450.00
print(f"Monto base: ${monto_base:.2f}")
print("\n>>>APLICANDO GESTION COMERCIAL....")

descuento = 0.0
total = monto_base
promo = input("¿Cuenta con codigo de Promocoin?((SI/NO):").upper()
if promo == "SI":
        codigo = input("codigo:").upper()
        if codigo == "PROMO_ESTUDIANTE":
            descuento = monto_base * 0.20
            total = monto_base - descuento
            print("[SISTEMA]: Validando codigo...¡EXITO! (Descuento del 20% aplicado).")
        else:
             print("[SISTEMA]: codigo invalido")
            
    
    #impresion del ticket
print("\nResumen de reserva #995:")
print(f"Usuario: {user1.nombre}")
print(f"Funcion: {pelicula1.titulo} (20:00 hrs)")
print(f"Asientos: [{','.join(seleccion)}]")
print(f"Total Final: ${total:.2f} (Ahorraste ${descuento:.2f})")
print("Estado: PAGADA. Ticket generado en PDF.")
