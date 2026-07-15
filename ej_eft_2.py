mascotas = {
    'C01': ['Bobby', 'Perro', '10-07-2026'],
    'C02': ['Garfield', 'Gato', '12-07-2026']
}
atenciones = {
    'C01': [35000, 2],
    'C02': [15000, 1]
}
def mostrar_menu():
    print('==========MENÚ==========')
    print('1. Agregar mascota')
    print('2. Modificar especie.')
    print('3. Eliminar registro.')
    print('4. Contar por especie.')
    print('5. Calcular costo final.')
    print('6. Salir.')
def leer_opcion():
    while True:
        try:
            opcion=int(input('Ingrese opcion (1-6): '))
            if opcion>=1 and opcion<=6:
                return opcion
            print('ERROR! seleccione una opcion valida.')
        except:
            print('ERROR! la opcion debe ser un numero entero entre el 1 y 6.')
def validar_chip(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_nombre(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_especie(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_fecha(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_costo_atencion(valor):
    try:
        costo=float(valor)
        if costo>=0:
            return True
        return False
    except:
        return False
def validar_cantidad_medicamentos(valor):
    try:
        costo=int(valor)
        if costo>=0:
            return True
        return False
    except:
        return False
def agregar_mascota(chip,nombre,especie,fecha,costo_atencion,cantidad,mascotas,atenciones):
    if chip in mascotas:
        print('Ingreso ya existe.')
        return
    mascotas[chip]=[nombre,especie,fecha]
    atenciones[chip]=[float(costo_atencion),int(cantidad)]
    print('Ingreso de mascota exitoso.')
def buscar_ingreso(chip,mascotas):
    for k in mascotas:
        if k==chip:
            return True
    return False
def modificar_especie(chip,especie,mascotas):
    if buscar_ingreso(chip,mascotas):
        for k,v in mascotas.items():
            if k==chip:
                v[1]=especie
                return True
    return False
def Eliminar_ingreso(chip,mascotas,atenciones):
    if buscar_ingreso(chip,mascotas):
        mascotas.pop(chip)
        atenciones.pop(chip)
        return True
    return False
def contar_especie(especie,mascotas):
    contador=0
    for v in mascotas.values():
        if v[1]==especie:
            contador+=1
    if contador==0:
        print('No existen mascotas de esa especie.')
    print(f'la cantidad de mascotas de la especie {especie} es {contador}.')
def calcular_costo(chip,mascotas,atenciones,especie,cantidad,Gato,descuento,costo):
    if buscar_ingreso(chip,mascotas):
        for v in mascotas.values():
            if v[1]==especie:
                for v in atenciones.values():
                    if v[1]==cantidad:
                        if especie==Gato and cantidad>1:
                            descuento=costo-5000
                            print('Descuento activado.')
                        else:
                            descuento=0
                            print('No hay descuento.')         
while True:
    mostrar_menu()
    opcion=leer_opcion()
    if opcion==1:
        while True:
            chip=input('Ingrese el chip de su mascota: ')
            if validar_chip(chip):
                break
            print('Ingrese un chip valido.')
        while True:
            nombre=input('Ingrese el nombre de su mascota: ')
            if validar_nombre(nombre):
                break
            print('El campo no puede estar vacio.')
        while True:
            especie=input('Ingrese especie de su mascota: ')
            if validar_especie(especie):
                break
            print('El campo no puede estar vacio.')
        while True:
            fecha_ingreso=input('Ingrese fecha de ingreso: ')
            if validar_fecha(fecha_ingreso):
                break
            print('El campo no puede estar vacio.')
        while True:
            costo_atencion=input('Ingrese el costo de la atencion: ')
            if validar_costo_atencion(costo_atencion):
                break
            print('Ingrese un numero valido.')
        while True:
            cantidad_medicamentos=input('Ingrese cantidad de medicamentos de su mascota: ')
            if validar_cantidad_medicamentos(cantidad_medicamentos):
                break
            print('Ingrese un numero entero valido.')
        agregar_mascota(chip,nombre,especie,fecha_ingreso,costo_atencion,cantidad_medicamentos,mascotas,atenciones)
    elif opcion==2:
        chip=input('Ingrese el chip de la especie a modificar: ')
        especie=input('Ingrese la especie nueva: ')
        if modificar_especie(chip,especie,mascotas):
            print('Especie de la mascota modificada.')
        else:
            print('Ingreso no existe.')
    elif opcion==3:
        chip=input('Ingrese el chip del ingreso a eliminar: ')
        if Eliminar_ingreso(chip,mascotas,atenciones):
            print('Ingreso eliminado.')
        else:
            print('Ingreso no existe')
    elif opcion==4:
        especie=input('Ingrese especie que quiera contar: ')
        contar_especie(especie,mascotas)
    elif opcion==5:
        especie=input('Ingrese especie de su mascota: ')
        medicamentos=input('Ingrese la cantidad de medicamentos')
        calcular_costo(mascotas,atenciones,especie,medicamentos)
    elif opcion==6:
        print('Gracias, Adiós!')
        break