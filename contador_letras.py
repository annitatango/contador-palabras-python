# paso 1: solicitar entrada al usuario
from operator import le


palabra_ingresada = input("Por favor, ingrese una palabra: ")


#paso 2: contar la cantidad de letras
cantidad_letras = len(palabra_ingresada)                            

#paso 3: mostrar al ususario el resultado
print("La cantidad de letras en la palabra ingresada es:", cantidad_letras)

