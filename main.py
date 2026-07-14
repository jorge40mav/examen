from validaciones import *

arreglos = {

  "FLO1": ["Ramo Primavera", "ramo", "rosado", "M", True, "primavera"],

  "FLO2": ["Caja Elegante", "caja", "blanco", "L", True, "todo año"],

  "FLO3": ["Ramo Solar", "ramo", "amarillo", "S", False, "verano"]

}

bodega = {

  "FLO1": [15990, 8],

  "FLO2": [29990, 3],

  "FLO3": [9990, 12]

}



while True:

  print("\n========== MENÚ PRINCIPAL ==========")

  print("1. Unidades por tipo de arreglo")

  print("2. Búsqueda por rango de precio")

  print("3. Actualizar precio")

  print("4. Agregar arreglo")

  print("5. Eliminar arreglo")

  print("6. Salir")

  print("====================================")

  opcion = leer_opcion()

  if opcion == 1:

    tipo = input("Ingrese tipo: ")

    unidades_tipo(tipo, arreglos, bodega)



  elif opcion == 2:

    while True:

      try:

        p_min = int(input("Ingrese precio mínimo: "))

        p_max = int(input("Ingrese precio máximo: "))

        if p_min <= p_max:

          break

        else:

          print("El precio mínimo debe ser menor o igual al máximo.")

      except:

        print("Debe ingresar valores enteros")

    busqueda_precio(p_min, p_max, arreglos, bodega)

  elif opcion == 3:

    while True:

      codigo = input("Ingrese código: ")

      try:

        nuevo = int(input("Ingrese nuevo precio: "))

        if actualizar_precio(codigo, nuevo, bodega):

          print("Precio actualizado")

        else:

          print("El código no existe")

      except:

        print("Precio inválido")

      seguir = input("¿Desea actualizar otro precio (s/n)? ")

      if seguir.lower() == "n":



        break



  elif opcion == 4:

    codigo = input("Código: ").upper()

    nombre = input("Nombre: ")

    tipo = input("Tipo: ")

    color = input("Color principal: ")

    tamano = input("Tamaño (S/M/L): ").upper()

    tarjeta = input("¿Incluye tarjeta? (s/n): ").lower()

    temporada = input("Temporada: ")



    try:

      precio = int(input("Precio: "))

      unidades = int(input("Unidades: "))

    except:

      print("Precio o unidades inválidos")

      continue



    if not validar_texto(codigo):

      print("Código inválido")

    elif not validar_texto(nombre):

      print("Nombre inválido")

    elif not validar_texto(tipo):

      print("Tipo inválido")

    elif not validar_texto(color):

       print("Color inválido")

    elif not validar_tamano(tamano):

      print("Tamaño inválido")

    elif not validar_tarjeta(tarjeta):

      print("Tarjeta inválida")

    elif not validar_texto(temporada):

      print("Temporada inválida")

    elif not validar_precio(precio):

      print("Precio inválido")

    elif not validar_unidades(unidades):

      print("Unidades inválidas")

    else:

      incluye = tarjeta == "s"

      if agregar_arreglo(

         codigo, nombre, tipo, color, tamano,

        incluye, temporada, precio, unidades,

        arreglos, bodega

      ):

        print("Arreglo agregado")

      else:

        print("El código ya existe")



  elif opcion == 5:

    codigo = input("Ingrese código: ")

    if eliminar_arreglo(codigo, arreglos, bodega):

      print("Arreglo eliminado")

    else:

      print("El código no existe")



  elif opcion == 6:

    print("Programa finalizado.")

    break