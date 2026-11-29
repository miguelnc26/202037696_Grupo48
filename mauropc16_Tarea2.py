# ESCENARIO 2: Código Auditado y Refactorizado
# Diego Mauricio Pérez Castaño

presion = 5.0 # inicializar Variable

for lectura in range(10):
    print(f"\nLa Presión Actual es: {presion:.1f} Bar")

    if presion >= 6.0:   
        print("CRÍTICO: Ruptura inminente. Abortar.")
        break

    elif presion < 2.0:
        print("Acción: Inyectando presión a la red")
        presion += 0.5

    elif presion >= 2.0 and presion <= 4.5:
        print("Acción: Flujo nominal estabilizado")
        presion += 0.1
        
    else:
        print("Acción: Purga de emergencia abierta")
        presion -= 0.8

print("\nFINALIZÓ EL CICLO DE MONITOREO ")