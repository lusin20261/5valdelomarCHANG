print("====================== ")
print(" MI CULADORA   ")
print("====================== ")

while True:
  print("")
  print(" ¿ Que operacion deseas realizar ? ")
  print("1. sumar")
  print("2. Restarr")
  print("3. salir")
  print(" ----------------------------------")

  opcion = input ("Eligo una opción ")

  if opcion == "1":
    num1 = input("Ingresa el primer númeo: ")
    num1 = int(num1)
    num2 = input(" Ingresa el seundo númeo: ")
    num2 = int(num2)
    print("El resultaado de la suma es:", num1 + num2)

  elif opcion=="2":
    num1 = input_("Ingresa el primer número: ")
    num1 = int  (num1)
    num2 = input ("Ingresa el segundo número: ")
    num2 = int (num2)
    print ("El resultado de la resta es:" , num1-num2)

  elif opcion == "3":  
    print("¡Gracias pro usar la calculadora¡")
    break

  else:
    print("Opción incorrecta.Intenta nuevamente. ")

   # Aqúi podemos agregra más operaciones, como multiplicación y división.

print("======================")
print("   ¡HASTA PRONTO¡     ")
print("======================")