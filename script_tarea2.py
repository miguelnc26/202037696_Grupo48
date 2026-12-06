# Escenario 3: Sistema de Bombeo Hidroelectrico
# Sensor ultrasonico Microsonic
# Refactorizado por: Eduin Miguel Nunez Cobo

MAX_ITERACIONES = 20

nivel = 50
monitoreo = True
contador = 0

print("=== SISTEMA DE BOMBEO HIDROELECTRICO ===")
print(f"Nivel inicial: {nivel}%\n")

while monitoreo:
    contador += 1
    if contador > MAX_ITERACIONES:
        print("Limite de iteraciones alcanzado. Finalizando monitoreo.")
        monitoreo = False
        break

    if nivel == 0 or nivel == 100:
        estado = "ERROR: Falla de lectura del sensor"
        print(f"Iteracion {contador}: {estado}")
        monitoreo = False
    elif nivel < 15:
        estado = "Bomba encendida - Nivel bajo"
        print(f"Iteracion {contador}: {estado}")
        nivel += 5
    elif 15 <= nivel <= 85:
        estado = "Operacion hidraulica normal"
        print(f"Iteracion {contador}: {estado}")
        nivel += 2
    else:
        estado = "Bomba apagada - Tanque lleno"
        print(f"Iteracion {contador}: {estado}")
        nivel -= 4

    print(f"Nivel actual: {nivel:.0f}%\n")

print("=== FIN DEL MONITOREO ===")