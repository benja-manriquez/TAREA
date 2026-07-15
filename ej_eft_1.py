vehiculos = {
    'AA11':['Toyota Yaris','Toyota','12-07-2026'],
    'BB22':['Hyundai Accent','Hyundai','23-03-2026'],
    'CC33':['Kia Rio','Kia','19-09-2025']
}
costos = {
    'AA11':[45000,3],
    'BB22':[120000,5],
    'CC33':[0,0]
}
def mostrar_menu():
    print('============MENÚ============')
    print('1. Agregar vehiculo.')
    print('2. Modificar carga.')
    print('3. Elminar vehiculo.')
    print('4. Mostrar vehiculos por marca.')
    print('5. Calcular promedio de repuestos.')
    print('6. Salir.')
def leer_opcion():
    while True:
        try:
            opcion=int(input('Ingrese opcion (1-6): '))
            if opcion>=1 and opcion<= 6:
                return opcion
            print('ERROR! ingrese una opcion valida.')
        except:
            print('ERROR! opcion debe ser un numero entero del 1 al 6.')
def validar_patente(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_modelo(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_marca(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_fecha(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_total(valor):
    try:
        total=float(valor)
        if total>=0:
            return True
        return False
    except:
        return False
def validar_cantidad(valor):
    try:
        total=int(valor)
        if total>=0:
            return True
        return False
    except:
        return False
def agregar_vehiculo(patente,modelo,marca,fecha,total,cantidad,vehiculos,costos):
    if patente in vehiculos:
        print('Patente ya existe.')
        return
    vehiculos[patente]=[modelo,marca,fecha]
    costos[patente]=[total,cantidad]
    print('Vehiculo agregado exitosamente.')
def buscar_vehiculo(patente,diccionario):
    for k in diccionario:
        if k==patente:
            return True
    return False
def eliminar_vehiculo(patente,vehiculos,costos):
    if buscar_vehiculo(patente,vehiculos):
        vehiculos.pop(patente)
        costos.pop(patente)
        return True
    return False
def modificar_vehiculo(patente,marca,vehiculos):
    if buscar_vehiculo(patente,vehiculos):
        for k,v in vehiculos.items():
            if k==patente:
                v[1]=marca
                return True
    return False
def mostrar_vehiculos_marca(marca,vehiculos):
    contador=0
    for v in vehiculos.values():
        if v[1]==marca:
            contador+=1
    if contador==0:
        print('No hay vehiculos de esa marca.')
    else:
        print(f'Cantidad de vehiculos marca {marca}: {contador}.')


while True:
    mostrar_menu()
    opcion=leer_opcion()
    if opcion==1:
        while True:
            patente=input('Ingrese patente: ')
            if validar_patente(patente):
                break
            print('Ingrese una patente valida.')
        while True:
            modelo=input('Ingrese modelo: ')
            if validar_modelo(modelo):
                break
            print('Ingrese un modelo valido.')
        while True:
            marca=input('Ingrese marca: ')
            if validar_marca(marca):
                break
            print('Ingrese marca valida.')
        while True:
            fecha=input('Ingrese fecha: ')
            if validar_fecha(fecha):
                break
            print('Ingrese fecha valida.')
        while True:
            total=input('Ingrese total: ')
            if validar_total(total):
                break
            print('Ingrese total valido.')
        while True:
            cantidad=input('Ingrese cantidad: ')
            if validar_cantidad(cantidad):
                break
            print('Ingrese cantidad valida.')
        agregar_vehiculo(patente,modelo,marca,fecha,total,cantidad,vehiculos,costos)
    elif opcion==2:
        patente=input('Ingrese patente a modificar: ')
        marca=input('Ingrese la nueva marca')
        if modificar_vehiculo(patente,marca,vehiculos):
            print('marca modificada exitosamente.')
        else:
            print('Vehiculo no existe.')
    elif opcion==3:
        patente=input('Ingrese patente que quiera eliminar: ')
        if eliminar_vehiculo(patente,vehiculos,costos):
            print('Patente eliminada exitosamente.')
        else:
            print('Patente no existe.')
    elif opcion==4:
        marca=input('Ingrese marca a buscar: ')
        mostrar_vehiculos_marca(marca,vehiculos)
    elif opcion==5:
        pass
    elif opcion==6:
        print('Gracias por usar el programa.')
        break
