def leer_opcion():

  while True:

    try:

      opcion = int(input("Ingrese opción: "))

      if 1 <= opcion <= 6:

        return opcion

      else:

        print("Debe seleccionar una opción válida")

    except:

      print("Debe seleccionar una opción válida")



def buscar_codigo(codigo, bodega):

  codigo = codigo.upper()

  for cod in bodega:

    if cod.upper() == codigo:

      return True

  return False



def unidades_tipo(tipo, arreglos, bodega):

  total = 0

  tipo = tipo.lower()

  for codigo in arreglos:

    if arreglos[codigo][1].lower() == tipo:

      total += bodega[codigo][1]

  print("El total de unidades disponibles es:", total)



def busqueda_precio(p_min, p_max, arreglos, bodega):

  lista = []

  for codigo in bodega:

    precio = bodega[codigo][0]

    stock = bodega[codigo][1]

    if p_min <= precio <= p_max and stock > 0:

      nombre = arreglos[codigo][0]

      lista.append(nombre + "--" + codigo)

  lista.sort()

  if len(lista) == 0:

    print("No hay arreglos en ese rango de precios.")

  else:

    print(lista)



def actualizar_precio(codigo, nuevo_precio, bodega):

  codigo = codigo.upper()

  if buscar_codigo(codigo, bodega):

    for cod in bodega:

      if cod.upper() == codigo:

        bodega[cod][0] = nuevo_precio

        return True

  return False



def validar_texto(texto):

  return texto.strip() != ""



def validar_tamano(tamano):

  return tamano.upper() in ["S", "M", "L"]



def validar_tarjeta(tarjeta):

  return tarjeta.lower() in ["s", "n"]



def validar_precio(precio):

  return precio > 0



def validar_unidades(unidades):

  return unidades >= 0



def agregar_arreglo(codigo, nombre, tipo, color, tamano,

          tarjeta, temporada, precio, unidades,

          arreglos, bodega):

  if buscar_codigo(codigo, bodega):

    return False

  arreglos[codigo] = [nombre, tipo, color, tamano, tarjeta, temporada]

  bodega[codigo] = [precio, unidades]

  return True



def eliminar_arreglo(codigo, arreglos, bodega):

  codigo = codigo.upper()

  if buscar_codigo(codigo, bodega):

    for cod in list(bodega.keys()):

      if cod.upper() == codigo:

        del arreglos[cod]

        del bodega[cod]

        return True

  return False


