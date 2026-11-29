# ESCENARIO 4: CÓDIGO REFACTORIZADO Y AUDITADO
# Analizador de Redes Eléctricas Trifásicas (Sensor de Potencia Eastron SDM630)
# Diego Mauricio Pérez Castaño
Sensor_sdm = {

    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250 },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100 },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52 }
}              
Consultas = 0
MAX_Consultas = 5  ##Controla, permite 5 consultas

print("CONSULTA DE DIRECCIÓN HEXADECIMAL O NOMBRE DE REGISTRO EN EL SENSOR SDM630 ")

while Consultas < MAX_Consultas:
    Consultas += 1                                  
    direccion = input(f" Ingrese la dirección hexadecimal que desea consultar: ").strip() ##Solictar dato al usuario
                                                                     
    Dir_encontrada = Sensor_sdm.get(direccion)  ###Uso del Método Seguro .get()
    
    if Dir_encontrada:
        print(f"\n ESPECIFICACIONES DEL REGISTRO EXISTENTE [{direccion}] ")
                                         
        fase = Dir_encontrada.get("phase")          #extraer los valores internos
        formato = Dir_encontrada.get("data_format")
        umbral = Dir_encontrada.get("alarm_threshold") 
        print(f" Fase asignada    : {fase}")
        print(f" Formato de datos : {formato}")
        print(f" Umbral de alarma : {umbral}\n")
    else:
        print(f"La dirección:'{direccion}' No se tiene en el Mapa de Registros del Datasheet.\n")                                  
if Consultas == MAX_Consultas:   # Fin por límite de 5 iteraciones
    print("¡¡¡Usted alcanzó el  máximo  consultas permitidas!!!")
print("\n Fin del Programa")
