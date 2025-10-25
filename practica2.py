while True:
 def numero_valido ():
    while True:
        try:
            numero= input("ingrese un numero entero:")
            numero_correcto= int(numero)

            if numero_correcto > 0:
                return numero_correcto
            
            else:
                print ("Programa finalizado")
                quit()
        
        except ValueError:
            print("Programa finalizado")
            quit()

 numero_ingresado = numero_valido()
 print("---Comenzar programa---")

 palabra_ingresada = input("Ingrese una palabra o frase:")
 cantidad_caracteres= len(palabra_ingresada)
 print(f" La cantidad de caracteres ingresados es: {cantidad_caracteres}")

 import math
 numero_factorial = math.factorial(cantidad_caracteres)
 print (f"Su factorial es: {numero_factorial}")

 par_impar = numero_factorial % 2 == 0

 if par_impar == True:
    print ("El factorial de la cantidad de caracteres ingresados es par.")
 else:
    print ("El factorial de la cantidad de caracteres ingresados es impar.")



