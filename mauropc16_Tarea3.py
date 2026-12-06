# Escenario 4: Codigo refactorizado y auditado
# Analizador de redes electricas trifasicas (Sensor Eastron SDM630)
# Diego Mauricio Perez Castano

MAX_CONSULTAS = 5  # Controla y permite hasta 5 consultas

sensor_sdm = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52,
    },
}

consultas = 0

print("CONSULTA DE REGISTRO HEXADECIMAL EN EL SENSOR SDM630")

while consultas < MAX_CONSULTAS:
    consultas += 1
    direccion = input(
        "Ingrese la direccion hexadecimal que desea consultar: "
    ).strip()  # Solicitar dato al usuario
    dir_encontrada = sensor_sdm.get(direccion)  # Consulta segura con .get()

    if dir_encontrada:
        fase = dir_encontrada.get("phase")
        formato = dir_encontrada.get("data_format")
        umbral = dir_encontrada.get("alarm_threshold")
        print(f"\nESPECIFICACIONES DEL REGISTRO EXISTENTE [{direccion}]")
        print(f"Fase asignada    : {fase}")
        print(f"Formato de datos : {formato}")
        print(f"Umbral de alarma : {umbral}\n")
    else:
        print(
            f"La direccion '{direccion}' no se encuentra en el mapa de "
            "registros del datasheet.\n"
        )

if consultas == MAX_CONSULTAS:  # Fin por limite de iteraciones
    print("Usted alcanzo el maximo de consultas permitidas.")

print("\nFin del programa.")