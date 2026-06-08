cupos_disponibles = 75
cap_max = 75
historial_reservas = 0

print('¡Bienvenido al sistema de gestión de cupos del Gimnasio Titan!')

while True:
    print('*** MENU PRINCIPAL ***')
    print('1. Cupos disponibles.')
    print('2. Realizar reserva.')
    print('3. Cancelar reserva.')
    print('4. Historial de reservas.')
    print('5. Salir')
    
    opc=input('Seleccione una opción (1-5): ')

    if opc=='1':
        print(f'Cupos disponibles: {cupos_disponibles}')
    elif opc=='2':
        while True:
            try:
                cantidad_reserva=int(input('Ingrese la cantidad de cupos a reservar: '))
                if cantidad_reserva<=0:
                    print('ERROR! la cantidad a reservar debe ser mayor a 0.')
                elif cantidad_reserva>cupos_disponibles:
                    print(f'ERROR! no puedes superar la cantidad de cupos: {cupos_disponibles}')
                else:
                    cupos_disponibles-=cantidad_reserva
                    historial_reservas+=cantidad_reserva
                    print('Reserva exitosa!')
                    break
            except:
                print('ERROR! debe ingresar un numero entero.')
    elif opc=='3':
        while True:
            try:
                cantidad_cancelar=int(input('Ingrese la cantidad de cupos a cancelar'))
                if cantidad_cancelar<=0:
                    print('ERROR! la cantidad a cancelar debe ser mayor a 0')
                elif cupos_disponibles+cantidad_cancelar>cap_max:
                    print('ERROR! no se puede exceder el limite de capacidad')
                else:
                    cupos_disponibles+=cantidad_cancelar
                    historial_reservas-=cantidad_cancelar
                    print('Exito!')
                    break
            except:
                print('ERROR! debe ingresar un numero entero')
    elif opc=='4':
        print(f'Total de reservas activas en la sesion: {historial_reservas}')
    elif opc=='5':
        print('Gracias por utilizar nuestro software, hasta la próxima.')
        break
    else:
        print('Opción no válida. Intente nuevamente.\n')