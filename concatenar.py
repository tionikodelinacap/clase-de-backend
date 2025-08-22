# True

# False

# nombre = "nicolas"
# saludo = " wena llegaste maldito"

# # unir = nombre + saludo  o
# unir = nombre +""+ saludo
# unir2 = f"bienvenido {nombre} al curso"

# print(unir)
# print(unir2)

# edad = 20
# if edad > 18:
#     print("puedes pasar")
# else:
#     print("no puedes maldito")
    
# ingresar = input("quien eres?")

# if ingresar.lower() == "aa":     #este sirve para si pones a es verdadero 
#     print("no pasaras hijo del pico")
# else:        #si pones otra letra pasa 
#     print("ya pasa maraca, pasa ")
    
print("ingresa tus 3 notas para saber si aprueba o no")
ingresa = float(input("ingresa nota1="))
ingresa2 = float(input("ingresa nota2="))
ingresa3 = float(input("ingresa nota3="))

#SumaDeNotas = ingresa + ingresa2 + ingresa3 
promedio = (ingresa + ingresa2 + ingresa3 )/3
if promedio >= 4.0:
    print(f"pasaste maldito un crack con nota {promedio}")
else:
    print(f"pa la otra mi rey {promedio}")