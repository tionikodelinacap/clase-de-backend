# milista = ["nicolas", "alumno", 24, 1.71, "inge, informatica"]
# print(milista[2]) #[2] elige de donde parte 


# misnumeros =[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# misnumeros.append(11)

# misnumeros.remove(5)

# print(misnumeros)

#Ingresa dos numeros - los van a sumar - restar - multiplicar y van a mostrar cada resultado

print("ingrese 2 numeros para sumar, restar y multiplicar ") 

numero = float(input("ingrese el primer numero = "))
numero2 = float(input("ingrese el segundo numero = "))

suma = numero + numero2
resta = numero - numero2
multiplicacion = numero * numero2

print(f"resultado de la suma es = {suma}")
print(f"resultado de la resta es = {resta}")
print(f"resultado de la multiplicacion es = {multiplicacion}")

print(f" los resultados son suma= {suma}",f"resta = {resta}",f"multiplicacion= {multiplicacion}")
