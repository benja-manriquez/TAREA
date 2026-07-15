reservas=[]
while True:
    print('Programa iniciado')
    break
def mostrar_menu():
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Registrar reserva")
    print("2. Buscar reserva")
    print("3. Eliminar reserva")
    print("4. Actualizar confirmaciones")
    print("5. Mostrar reservas")
    print("6. Salir")
def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción: "))
            if opcion >= 1 and opcion <= 6:
                return opcion
            print("Error: debe ingresar una opción entre 1 y 6")
        except:
            print("Error: debe ingresar un número")
def validar_codigo_reserva(valor):
    if len(valor) == 7 and valor[0].upper() == "R" and " " not in valor:
        return True
    return False
def validar_nombre_solicitante(valor):
    texto_sin_espacios = valor.replace(" ", "")
    if len(valor) >= 5 and texto_sin_espacios.isalpha():
        return True
    return False
def validar_tipo_sala(valor):
    if valor.upper() in ["P", "M", "G"]:
        return True
    return False
def validar_cantidad_personas(valor):
    try:
        cantidad = int(valor)
        if cantidad >= 2 and cantidad <= 20:
            return True
        return False
    except:
        return False
def validar_horas_reserva(valor):
    try:
        horas = int(valor)
        if horas >= 1 and horas <= 8:
            return True
        return False
    except:
        return False
def buscar_reserva(reservas, codigo_reserva):
    for posicion in range(len(reservas)):
        if reservas[posicion]["codigo_reserva"].upper() == codigo_reserva.upper():
            return posicion
    return -1
def agregar_reserva(reservas):
    while True:
        codigo_reserva = input("Ingrese código de reserva: ")
        if not validar_codigo_reserva(codigo_reserva):
            print("Error: Código inválido")
            continue
        if buscar_reserva(reservas, codigo_reserva) != -1:
            print("Error: El código ya existe")
            continue
        break

    while True:
        nombre_solicitante = input("Ingrese nombre del solicitante: ")
        if validar_nombre_solicitante(nombre_solicitante):
            break
        print("Error: nombre inválido")

    while True:
        tipo_sala = input("Ingrese tipo de sala (P/M/G): ")
        if validar_tipo_sala(tipo_sala):
            tipo_sala = tipo_sala.upper()
            break
        print("Error: tipo de sala inválido")

    while True:
        cantidad_personas = input("Ingrese cantidad de personas (2-20): ")
        if validar_cantidad_personas(cantidad_personas):
            cantidad_personas = int(cantidad_personas)
            break
        print("Error: cantidad inválida")

    while True:
        horas_reserva = input("Ingrese horas de reserva (1-8): ")
        if validar_horas_reserva(horas_reserva):
            horas_reserva = int(horas_reserva)
            break
        print("Error: horas inválidas")
    reserva = {
        "codigo_reserva": codigo_reserva,
        "nombre_solicitante": nombre_solicitante,
        "tipo_sala": tipo_sala,
        "cantidad_personas": cantidad_personas,
        "horas_reserva": horas_reserva,
        "confirmada": False
    }
    reservas.append(reserva)
    print("Reserva agregada correctamente.")
def eliminar_reserva(reservas, codigo_reserva):
    posicion = buscar_reserva(reservas, codigo_reserva)
    if posicion == -1:
        print("Reserva no encontrada")
    else:
        reservas.pop(posicion)
        print("Reserva eliminada correctamente")
def actualizar_confirmaciones(reservas):
    for reserva in reservas:
        if reserva["cantidad_personas"] >= 10:
            reserva["confirmada"] = True
        else:
            reserva["confirmada"] = False
    print("Confirmaciones actualizadas correctamente")
def mostrar_reservas(reservas):
    if len(reservas) == 0:
        print("No existen reservas registradas")
        return
    for reserva in reservas:
        print("\n------------------------------")
        print(f"Código: {reserva['codigo_reserva']}")
        print(f"Solicitante: {reserva['nombre_solicitante']}")
        print(f"Tipo de Sala: {reserva['tipo_sala']}")
        print(f"Cantidad de Personas: {reserva['cantidad_personas']}")
        print(f"Horas: {reserva['horas_reserva']}")
        print(f"Confirmada: {reserva['confirmada']}")
while True:
        mostrar_menu()
        opcion = leer_opcion()
        
        if opcion == 1:
            agregar_reserva(reservas)
        elif opcion == 2:
            codigo_reserva = input("Ingrese código de reserva a buscar: ")
            posicion = buscar_reserva(reservas, codigo_reserva)
            if posicion == -1:
                print("Reserva no encontrada")
            else:
                print(f"Reserva encontrada en la posición: {posicion}")
        elif opcion == 3:
            codigo_reserva = input("Ingrese código de reserva a eliminar: ")
            eliminar_reserva(reservas, codigo_reserva)
        elif opcion == 4:
            actualizar_confirmaciones(reservas)
        elif opcion == 5:
            mostrar_reservas(reservas)
        elif opcion == 6:
            print("Programa finalizado")
            break