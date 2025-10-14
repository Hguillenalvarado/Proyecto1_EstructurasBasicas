
# importar operaciones
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))


from modules import operaciones

#Solicitar al usuario dos numeros
while True:
    try: 
        num1=int(input("Indicar un numero cualquiera: "))
        num2=int(input("Indicar otro numero cualquiera: "))
        break

    except ValueError:
        print("Error: Debe ingresar solo números.")    

#Calculos

resultado1 = operaciones.sumar(num1,num2)
resultado2 = operaciones.restar(num1,num2)

#Mostrar resultados

print(f"El resultado de la suma de los numeros es {resultado1} y el de la resta es {resultado2}")


