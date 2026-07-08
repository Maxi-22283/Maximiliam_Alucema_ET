planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True,'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],   
}

inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15],  
}

def uimenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    
    while True:
        try:
            opcion = int(input("Ingrese una opcion: "))
        
        except ValueError:
            print("ERROR: Debes ingresar un valor numerico.")
        
        else:
            return opcion

def cupos_tipo(planes, tipo, inscrip):

    for i in planes.keys():

        if planes[i][1] == tipo:
            total += inscrip[i][1]

    print(f"Cupos disponibles para el tipo de plan {tipo}: {total}")

def busqueda_precio(p_min, p_max, planes, inscrip):

    if p_min == 0 or p_max == 0:
        print("ERROR: ambos valores deben ser mayor a 0")
    else:
        if p_min <= p_max:

            encontrado = []

            for i in inscrip.keys():

                if p_min >= inscrip[i][0] and p_max <= inscrip[i][0]:

                    encontrado.append[inscrip[i]]
                    print(encontrado)
        
        if len(encontrado) != 0:
            for i  in range(len(encontrado)):

                print("Planes encontrados de acuerdo a su presupuesto: ")
                for i in range:
                    print(f"{planes[encontrado[i][0]]}--{encontrado,{i}}")
            
            else:
                print("No se han encontrado ningun plan d acuerdo a su precio.")
codigo = 0
def buscar_codigo(code, planes):

    for i in planes.keys():

        if planes[i] == codigo:
            return True
    
    return False
    

def actualizar_precio(code, nuevo_precio, planes, inscrip):
    encontrado = buscar_codigo(codigo, planes)

    if encontrado == True:
        inscrip[codigo][0] = nuevo_precio
        check = True
    else:
        check = False
    return check

def val_codigo(codigo, planes):

    if codigo.strip() != "":
        check = True
        for i in planes.keys():
            if planes[i] == codigo:
                check = False
                break
    else:
        check = False
    return check

def val_nombre(nombre, planes):
    if nombre.strip() != "":
        check = True

        for i in planes.keys():
            if planes[i][0] == nombre:
                check = False
                break
    else:
        check = False

def val_tipo(tipo):
    if tipo == "mensual" or tipo == "trimestral" or tipo == "anual":
        Check = True
    
    else:
        Check = False
    
    return Check

def val_duracion(duracion):

    try:
        duracion = int(duracion)

    except ValueError:
        Check = False
    
    else:
        if duracion > 0:
            Check = False
    
    return Check

def val_piscina(piscina):
    if piscina == "s":
        acceso = True
    
    else:
        acceso = False
    
    return acceso

def val_clases(clases):

    if clases == "s":
        acceso = True
    
    else:
        acceso = False
    return acceso

def horario(horario):
    if horario.strip() != "":
        check = True
    
    else:
        check = False
    
    return check

def val_precio(precio):
    try:
        precio = int(precio)
    except ValueError:

        check = False
    return check





        


            


#####
opt = 0

while opt != 6:
    uimenu()
    opt = leer_opcion()

    match opt:
        case 1:
            buscart = input("Ingrese el tipo de plan que quiere buscar: ").lower().strip()
            cupos_tipo(planes, buscart, inscripciones)


        case 2:
            try:
                preciomin = int(input("Ingrese el precio minimo: "))
                preciomax = int(input("Ingrese el precio maximo: "))
            
            except ValueError:
                print("ERROR: solo puedes ingresar valores numericos.")
            
            else:
                busqueda_precio(preciomin, preciomax)


        
        case 3:
            code = input("Ingrese el codigo del plan que quiere actualizar: ")

            try:
                precio = int(input("Ingrese el nuevo precio que quiere asignarle: "))
            
            except ValueError:
                print("ERROR: debes ingresar valores numericos.")
            
            else:
                cambiado = actualizar_precio(code, precio, planes, inscripciones)
                if cambiado == True:
                    print("Precio actualizado.")
                
                else:
                    print("El codigo no existe.")
        
        case 4:
            while True:
                codigo = input("Ingrese el codigo del nuevo plan: ")
                check_codigo = val_codigo(codigo, planes)

                if check_codigo == False:
                    print("Codigo mal ingresado o no existe.")
                    break

                nombre = input("Ingrese el nombre del nuevo plan: ")
                check_nombre = val_nombre(nombre)

                if check_nombre == False:
                    print("Nombre mal ingresado.")
                    break

                tipo = input("Ingrese el tipo del nuevo plan: ")
                check_tipo = val_tipo(tipo)

                if check_tipo == False:
                    print("El tipo del nuevo plan ingresado no es valido.")


                precio = input("ingrese el tipo del nuevo plan: ")
                check_precio = val_precio(precio)

                if check_precio == False:
                    print("El precio ingresado no es valido.")

                cupos = input("Ingrese los cupos del nuevo plan: ")
                check_cupos = val_cupo(cupos)

                if check_cupos == False:
                    break
        

 
        
        case 5:
            codigo = input("Ingrese el codigo que quiere eliminar: ")
        
        case 6:
            print("Programa finalizado.")
        
        case _:
            print("Esta opcion no está en la lista.")


        