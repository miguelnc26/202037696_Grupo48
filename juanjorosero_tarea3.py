    # Escenario 3: Mapa de registros Modbus TUF
MAX_CONSULTAS = 3  # Limite maximo de consultas permitidas

modbus_tuf = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding",
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input",
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding",
    },
}

consultas = 0  # Contador inicializado en cero

while consultas < MAX_CONSULTAS:
    direccion = input("Ingrese el numero de registro: ").strip()
    registro_encontrado = modbus_tuf.get(direccion)
    print(registro_encontrado)  # Imprime el registro encontrado
    consultas += 1  # Incrementa el contador de consultas

if consultas >= MAX_CONSULTAS:  # Limite de consultas alcanzado
    print("Ha excedido el numero maximo de consultas.")