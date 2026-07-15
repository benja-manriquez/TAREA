def validar_codigo_prestamo(valor):
    if len(valor) == 6 and valor[0].upper() == "P" and " " not in valor:
        return True
    return False
def validar_titulo_libro(valor):
    if len(valor) >= 5 and not valor.isdigit():
        return True
    return False
def validar_categoria(valor):
    if valor.upper() in ["A", "L", "C"]:
        return True
    return False
def validar_dias_prestamo(valor):
    try:
        dias = int(valor)
        if dias >= 1 and dias <= 30:
            return True
        return False
    except:
        return False
def validar_multa_pendiente(valor):
    try:
        multa = float(valor)
        if multa >= 0:
            return True
        return False
    except:
        return False
def mostrar_menu():
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Registrar préstamo")
    print("2. Buscar préstamo")
    print("3. Eliminar préstamo")
    print("4. Actualizar seguimiento")
    print("5. Mostrar préstamos")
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
def buscar_prestamo(prestamos, codigo_prestamo):
    for posicion in range(len(prestamos)):
        if prestamos[posicion]["codigo_prestamo"].upper() == codigo_prestamo.upper():
            return posicion
    return -1
def agregar_prestamo(prestamos):
    while True:
        codigo_prestamo = input("Ingrese código de préstamo: ")
        if not validar_codigo_prestamo(codigo_prestamo):
            print("Error: Código inválido (Debe empezar con P, tener 6 caracteres y sin espacios).")
            continue
        if buscar_prestamo(prestamos, codigo_prestamo) != -1:
            print("Error: El código de préstamo ya existe.")
            continue
        break
    while True:
        titulo_libro = input("Ingrese título del libro: ")
        if validar_titulo_libro(titulo_libro):
            break
        print("Error: Título inválido (Mínimo 5 caracteres y no puede ser solo números).")
    while True:
        categoria = input("Ingrese categoría (A=Académico, L=Literatura, C=Ciencia): ")
        if validar_categoria(categoria):
            categoria = categoria.upper()
            break
        print("Error: Categoría inválida.")
    while True:
        dias_prestamo = input("Ingrese días de préstamo (1-30): ")
        if validar_dias_prestamo(dias_prestamo):
            dias_prestamo = int(dias_prestamo)
            break
        print("Error: Días inválidos.")
    while True:
        multa_pendiente = input("Ingrese multa pendiente: ")
        if validar_multa_pendiente(multa_pendiente):
            multa_pendiente = float(multa_pendiente)
            break
        print("Error: Multa inválida (Debe ser un número mayor o igual a 0).")
    prestamo = {
        "codigo_prestamo": codigo_prestamo,
        "titulo_libro": titulo_libro,
        "categoria": categoria,
        "dias_prestamo": dias_prestamo,
        "multa_pendiente": multa_pendiente,
        "seguimiento": False
    }
    prestamos.append(prestamo)
    print("Préstamo registrado correctamente.")
def eliminar_prestamo(prestamos, codigo_prestamo):
    posicion = buscar_prestamo(prestamos, codigo_prestamo)
    if posicion == -1:
        print("Préstamo no encontrado.")
    else:
        prestamos.pop(posicion)
        print("Préstamo eliminado correctamente.")
def actualizar_seguimiento(prestamos):
    for prestamo in prestamos:
        if prestamo["multa_pendiente"] >= 5000:
            prestamo["seguimiento"] = True
        else:
            prestamo["seguimiento"] = False
    print("La actualización fue realizada correctamente.")
def mostrar_prestamos(prestamos):
    if len(prestamos) == 0:
        print("No existen préstamos registrados.")
        return
    for prestamo in prestamos:
        print("\n------------------------------")
        print(f"Código: {prestamo['codigo_prestamo']}")
        print(f"Libro: {prestamo['titulo_libro']}")
        print(f"Categoría: {prestamo['categoria']}")
        print(f"Días de Préstamo: {prestamo['dias_prestamo']}")
        print(f"Multa Pendiente: ${prestamo['multa_pendiente']:.0f}")
        print(f"Requiere Seguimiento: {prestamo['seguimiento']}")
prestamos = []
while True:
    mostrar_menu()
    opcion = leer_opcion()
        
    if opcion == 1:
        agregar_prestamo(prestamos)
    elif opcion == 2:
        cod = input("Ingrese código a buscar: ")
        posicion = buscar_prestamo(prestamos, cod)
        if posicion == -1:
                print("El préstamo no existe.")
        else:
                print(f"Préstamo encontrado en la posición: {posicion}")
    elif opcion == 3:
        cod = input("Ingrese código a eliminar: ")
        eliminar_prestamo(prestamos, cod)
    elif opcion == 4:
        actualizar_seguimiento(prestamos)
    elif opcion == 5:
        mostrar_prestamos(prestamos)
    elif opcion == 6:
        print("Programa finalizado. ¡Hasta pronto!")
        break