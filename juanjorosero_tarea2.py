# Auditoria del sistema de banco de baterias
MAX_LECTURAS = 10

chequeo_baterias = False
lecturas = 0

while lecturas < MAX_LECTURAS:
    lecturas += 1
    voltios = float(
        input("Introduce el voltaje registrado: ")
    )
    if voltios > 30:
        print("PELIGRO, sobretension extrema. Rele abierto")
        actuador = True
    elif voltios < 21:
        print("Proteccion, desconexion de carga por descarga")
        actuador = False
        voltios += 1.0
    elif voltios <= 27.5:
        print("Proteccion, sistema en flotacion")
        actuador = False
        voltios += 0.2
    elif voltios <= 30:
        print("Proteccion, disipador termico activado")
        actuador = False
    else:
        voltios -= 1.5        