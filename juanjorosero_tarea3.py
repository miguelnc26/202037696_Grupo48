# ESCENARIO 3: Código corregido 
modbus_tuf = { 
    "0x01": {"unit":"m3/h","multiplier": 0.1,"modbus_type":"Holding" 
    }, 
    "0x03": {"unit":"m/s","multiplier": 0.01,"modbus_type":"Input" 
    }, 
    "0x09": {"unit":"m3","multiplier": 1.0,"modbus_type":"Holding" 
    } 
} 
consulta = 0 #CONTADOR DEFINIDO EN CERO 
while True:    
    #SOLICITA DIRECCION DE MEMORIA
    dir = input("Ingrese el número de regsistro: ")
    # CREA VARIABLE X CON INFORMACION DE MEMORIA REQUERIDA
    x = modbus_tuf.get(dir) 
    print(x) #IMPRIME LA VARIABLE X 
    consulta += 1 # INCREMENTA CONTADOR 
    if consulta >= 3: #LÍMITE DE LA CONSULTA 
        print("Ha excedido el número máximo de consultas") 
        break #ROMPE EL CICLO 