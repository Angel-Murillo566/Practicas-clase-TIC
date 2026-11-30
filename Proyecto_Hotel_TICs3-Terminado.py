huespedes={}
habitaciones={
    101:{
        "tipo": "Individual",
        "precio": 500,
        "estado": "Disponible"
    },
    102:{
        "tipo": "Doble",
        "precio": 800,
        "estado": "Disponible"
    },
    103:{
        "tipo": "Suite",
        "precio": 1200,
        "estado": "Disponible"
    }
}
def registrar_huesped():
       id = input("Ingresa el ID del huésped: ")
       if id in huespedes:
          print("Este huésped ya está registrado")
       else:
          nombre=input("Nobre: ")
          edad=int(input("Edad: "))
          telefono=input("Telefono: ")
          huespedes[id]={
             "nombre": nombre,
             "edad": edad,
             "telefono": telefono
          }
          print("Huésped registrado correctamente")
def eliminar_huesped():
   id = input("Ingresa la ID del huésped a eliminar: ")
   if id in huespedes:
      del huespedes[id]
      print("Huésped eliminado correctamente")
   else:
      print("No se encontro algun huesped con esa ID")
def buscar_huesped():
   id=input("Ingresa la ID del huésped que deseas buscar: ")
   if id in huespedes:
      print("=====HUÉSPED ENCONTRADO=====")
      print("ID:", id)
      print("Nombre:", huespedes[id]["nombre"])
      print("Edad:", huespedes[id]["edad"])
      print("Telefono:", huespedes[id]["telefono"])
   else:
      print("No se encontro ningun huésped con esa ID")
def mostrar_huespedes():
   if len(huespedes) == 0:
      print("No hay huéspedes registrados")
   else:
      print("=====LISTA DE HUÉSPEDES=====")
      for id, datos in huespedes.items():
         print("    ")
         print("ID: ",id)
         print("Nombre: ",datos["nombre"])
         print("Edad: ",datos["edad"])
         print("Telefono: ",datos["telefono"])
def consultar_habitaciones():
   print("=====HABITACIONES DEL HOTEL=====")
   for numero, datos in habitaciones.items():
      print("Habitacion:", numero)
      print("Tipo: ", datos["tipo"])
      print("Precio: ", datos["precio"])
      print("Estado: ",datos["estado"])
def realizar_reservacion():

    id = input("Ingresa el ID del huésped: ")

    if id not in huespedes:
        print("El huésped no está registrado")
        return

    numero = int(input("Ingresa el número de habitación: "))

    if numero not in habitaciones:
        print("La habitación no existe")

    elif habitaciones[numero]["estado"] == "Ocupada":
        print("La habitación ya está ocupada")

    else:
        reservaciones[id] = {
            "nombre": huespedes[id]["nombre"],
            "habitacion": numero,
            "precio": habitaciones[numero]["precio"]
        }

        habitaciones[numero]["estado"] = "Ocupada"

        print("Reservación realizada correctamente")
def cancelar_reservacion():

    id = input("Ingresa el ID del huésped: ")

    if id in reservaciones:

        numero = reservaciones[id]["habitacion"]

        del reservaciones[id]

        habitaciones[numero]["estado"] = "Disponible"

        print("Reservación cancelada correctamente")
    else:
        print("No se encontró ninguna reservación")
def mostrar_reservaciones():

    if len(reservaciones) == 0:
        print("No hay reservaciones registradas")

    else:
        print("\n--- RESERVACIONES DEL HOTEL ---")

        for id, datos in reservaciones.items():

            print("\nID del huésped:", id)
            print("Nombre:", datos["nombre"])
            print("Habitación:", datos["habitacion"])
            print("Precio:", datos["precio"])

reservaciones={}
while True:
    print("=====Hotel el gran hotel=====")
    print(" ")
    print("1. Regiatrar huésped")
    print(" ")
    print("2. Eliminar huésped")
    print(" ")
    print("3. Buscar huésped")
    print(" ")
    print("4. Mostrar huéspedes")
    print(" ")
    print("5. Consultar habitaciones")
    print(" ")
    print("6. Realizar reservación")
    print(" ")
    print("7. Cancelar reservación")
    print(" ")
    print("8. Mostrar reservación")
    print(" ")
    print("9. Salir")
    opcion=input("Selecciona una opción: ")
    if opcion == "1":
       registrar_huesped()
    elif opcion == "2":
       eliminar_huesped()
    elif opcion == "3":
       buscar_huesped()
    elif opcion == "4":
       mostrar_huespedes()
    elif opcion =="5":
       consultar_habitaciones()
    elif opcion == "6":
       realizar_reservacion()
    elif opcion == "7":
       cancelar_reservacion()
    elif opcion == "8":
       mostrar_reservaciones()
    elif opcion == "9":
     print("Gracias por utilizar Hotel el gran Hotel")
     break
    else:
     print("Opción no valida")
