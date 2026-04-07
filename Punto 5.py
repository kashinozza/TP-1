def romano_a_decimal(romano=[], diccionario=None):
    
    diccionario = {'I':1 , 'V':5 , 'X':10, 'L':50, 'C':100, 'D': 500, 'M': 1000}

    if not romano:
        return 0
    elif len(romano) ==1:
        return diccionario[romano[0]]
    elif diccionario[romano[0]] < diccionario[romano[1]]:
        return diccionario[romano[1]]-diccionario[romano[0]] + romano_a_decimal(romano[2:], diccionario)
    else:
        return diccionario[romano[0]] + romano_a_decimal(romano[1:], diccionario)

numero_romano = input("Ingrese un número romano: ").upper()

resultado = romano_a_decimal(numero_romano)
print("El valor decimal es:", resultado)