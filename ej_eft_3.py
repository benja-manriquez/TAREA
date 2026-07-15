socios = {
    '1111-1': ['Juan Perez', 'Oro', '10-01-2026'],
    '2222-2': ['Maria Lopez', 'Plata', '15-03-2026']
}
pagos = {
    '1111-1': [30000.0, 12],
    '2222-2': [25000.0, 3]
}
def mostrar_menu():
    print('==========MENÚ==========')
    print('1. Registrar socio.')
    print('2. Modificar plan.')
    print('3. Eliminar registro.')
    print('4. Contar por plan.')
    print('5. Calcular total.')
    print('6. Salir.')
def leer_opcion():
    while True:
        try:
            opcion=int(input('Ingrese opcion (1-6): '))
            if opcion>=1 and opcion<=6:
                return opcion
            print('ERROR! la opcion debe estar entre el 1 y 6.')
        except:
            print('ERROR! la opcion debe ser un numero entero valido (1-6)')
def validar_rut(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_nombre(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_plan(valor):
    if valor.strip().title() in ['Bronce','Plata','Oro']:
        return True
    return False
def validar_fecha(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_mensualidad(valor):
    try:
        mensualidad=float(valor)
        if mensualidad>=0:
            return True
        return False
    except:
        return False
def validar_meses_pagados(valor):
    try:
        meses_pagados=int(valor)
        if meses_pagados>=0:
            return True
        return False
    except:
        return False
def registrar_socio(rut,nombre,plan,fecha,mensualidad,meses_pagados,socios,pagos):
    if rut in socios:
        print('Socio ya esta registrado.')
        return
    socios[rut]=[nombre,plan,fecha]
    pagos[rut]=[float(mensualidad),int(meses_pagados)]
def buscar_socio(rut,socios):
    for k in socios:
        if k==rut:
            return True
    return False
def modificar_plan(rut,socios,plan):
    if buscar_socio(rut,socios):
        for k,v in socios.items():
            if k==rut:
                v[1]=plan
                return True
    return False
def eliminar_registro(rut,socios,pagos):
    if buscar_socio(rut,socios):
        socios.pop(rut)
        pagos.pop(rut)
        return True
    return False
def contar_plan(plan,socios):
    contador=0
    for v in socios.values():
        if v[1]==plan:
            contador+=1
    if contador==0:
        print('No hay socios con ese plan')
    else:
        print(f'La cantidad de socios con el plan {plan} son {contador}')
def calcular_total(rut,socios,pagos):
    if buscar_socio(rut,socios):
        plan=socios[rut][1]
        mensualidad_base=pagos[rut][0]
        meses_pagados=pagos[rut][1]
        total_sin_descuento=mensualidad_base*meses_pagados
        if plan.title()=='Oro' and meses_pagados>=12:
            porcentaje_descuento=0.15
            print('Felicidades! Aplica el descuento del 15% por Socio Oro anual')
        else:
            porcentaje_descuento=0.0
            print('No aplica descuento para este registro.')
        descuentos_pesos=total_sin_descuento*porcentaje_descuento
        total_final=total_sin_descuento-descuentos_pesos
        print(f'Total sin descuento:${total_sin_descuento}')
        print(f'Descuento aplicado: -${descuentos_pesos}')
        print(f'Precio final a pagar: ${total_final}')
    else:
        print('ERROR! el registro no existe.')
while True:
    mostrar_menu()
    opcion=leer_opcion()
    if opcion==1:
        while True:
            rut=input('Ingrese el rut que quiera asociar: ')
            if validar_rut(rut):
                break
            print('El campo no puede estar vacío')
        while True:
            nombre=input('Ingrese el nombre que quiera asociar: ')
            if validar_nombre(nombre):
                break
            print('El campo no puede estar vacío')
        while True:
            plan=input('Ingrese el plan que quiera ser (Broce, Plata, Oro): ')
            if validar_plan(plan):
                break
            print('El campo no puede estar vacío')
        while True:
            fecha=input('Ingrese fecha de registro: ')
            if validar_fecha(fecha):
                break
            print('El campo no puede estar vacío')
        while True:
            mensualidad=input('Ingrese costo de su mensualidad: ')
            if validar_mensualidad(mensualidad):
                break
            print('Ingrese un monto valído.')
        while True:
            meses_pagados=input('Ingrese cuantos meses pagados: ')
            if validar_meses_pagados(meses_pagados):
                break
            print('Ingrese un monto valído')
        registrar_socio(rut,nombre,plan,fecha,mensualidad,meses_pagados,socios,pagos)
    elif opcion==2:
        rut=input('Ingrese el RUT a modificar')
        plan=input('ingrese el plan al que se quiera cambiar: ')
        if validar_plan(plan):
            if modificar_plan(rut,socios,plan):
                print('Plan modificado exitosamente')
            print('El registro no existe')
        print('El plan no existe o no esta disponible.')
    elif opcion==3:
        rut_eliminar=input('Ingrese el RUT del ingreso que quiere eliminar.')
        if eliminar_registro(rut_eliminar,socios,pagos):
            print('Registro eliminado exitosamente.')
        else:
            print('El registro no existe.')
    elif opcion==4:
        plan=input('Ingrese el plan que quiera contar: ')
        contar_plan(plan,socios)
    elif opcion==5:
        rut_buscar=input('Ingrese el RUT del socio para calcular su total: ')
        calcular_total(rut_buscar,socios,pagos)
    elif opcion==6:
        print('Gracias por preferirnos, Adiós')
        break