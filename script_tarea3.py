# Tarea 3 - Mapeo de Datasheets a Diccionarios
# Escenario 2: Giroscopio e Inclinometro MPU6050
# Autor: Eduin Miguel Nunez Cobo

MAX_CONSULTAS = 5

# Diccionario anidado con los registros del sensor
registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}


# Funcion para consultar un registro por su direccion
def consultar_registro(direccion):
    datos = registro_mpu.get(direccion)
    if datos is None:
        print(f"\nLa direccion {direccion} no existe en el mapa.")
        print("Direcciones validas:", ", ".join(registro_mpu.keys()))
        return False
    print(f"\nRegistro: {direccion}")
    print(f"Nombre    : {datos['register_name']}")
    print(f"Mascara   : {hex(datos['bit_mask'])}")
    print(f"Frecuencia: {datos['sampling_rate']} Hz")
    return True


# Funcion para mostrar todos los registros disponibles
def mostrar_mapa_completo():
    print("\n=== MAPA DE REGISTROS MPU6050 ===")
    for direccion, datos in registro_mpu.items():
        nombre = datos["register_name"]
        mascara = hex(datos["bit_mask"])
        frecuencia = datos["sampling_rate"]
        print(f"{direccion}: {nombre} | {mascara} | {frecuencia} Hz")


# Programa principal
def main():
    print("=== SISTEMA DE CONSULTA - TAREA 3 ===")
    mostrar_mapa_completo()

    contador = 0

    while contador < MAX_CONSULTAS:
        direccion = input(
            "\nIngrese la direccion hexadecimal (o 'salir'): "
        ).strip()

        if direccion.lower() == "salir":
            print("Saliendo del sistema...")
            break

        if not direccion:
            print("Debe ingresar una direccion.")
            continue

        consultar_registro(direccion)
        contador += 1

    print("\n=== FIN DEL SCRIPT ===")


# Punto de entrada
if __name__ == "__main__":
    main()