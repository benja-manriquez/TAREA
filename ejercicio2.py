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
        pass
    elif opc=='3':
        pass
    elif opc=='4':
        print(f'Total de reservas activas en la sesion: {historial_reservas}')
    elif opc=='5':
        print('Gracias por utilizar nuestro software, hasta la próxima.')
        break
    else:
        print('Opción no válida. Intente nuevamente.\n')