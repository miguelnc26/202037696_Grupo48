# Escenario 2: Codigo auditado y refactorizado
# Diego Mauricio Perez Castano

presion = 5.0  # Inicializar variable de presion

for lectura in range(10):
    print(f"\nLa presion actual es: {presion:.1f} bar")
    if presion >= 6.0:
        print("CRITICO: Ruptura inminente. Abortar.")
        break
    elif presion < 2.0:
        print("Accion: Inyectando presion a la red")
        presion += 0.5
    elif presion <= 4.5:
        print("Accion: Flujo nominal estabilizado")
        presion += 0.1
    else:
        print("Accion: Purga de emergencia abierta")
        presion -= 0.8

print("\nFINALIZO EL CICLO DE MONITOREO ")