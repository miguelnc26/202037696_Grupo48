#Auditoria Sistema Banco de Ba
while True:
    voltios = float(input("introduce el voltaje registrado "))
    if voltios > 30:
        print(("PELIGRO, sobretensión extrema. Rele abierto"))
        actuador = True
          
    chequeo_baterias = False
        
    if voltios < 21:
        print(("Protección, desconexión de carga por descarga"))
        actuador = False
        voltios += 1.0
    elif voltios  >= 21 and voltios  <= 27.5:
        print(("Proteccion, sistema en flotación"))
        actuador = False
        voltios += 0.2
    elif voltios >= 27.6 and voltios <=30:
        print(("Proteccion, disipador térmico activado"))
        actuador = False
    else:
        voltios -= 1.5

        