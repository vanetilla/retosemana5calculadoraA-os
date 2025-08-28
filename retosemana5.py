print("¡¡ Hola bienvenido a la calculadora de diferencia de años !!")

while True:
    try:
        # 1. Solicitar al usuario el año actual y un año distinto.
        año_actual = int(input("Por favor introduce el año actual: "))
        año_diferente = int(input("Ahora agrega otro año para calcular: "))

        break
    except ValueError:
# se agrega except ValueError por si se ingresan letras no se bloquee el programa

        print("Error: Por favor, introduce un año válido usando solo números.")

# 2 Notifica si se ha ingresado dos veces el mismo año.
if año_diferente == año_actual:
    print("Has introducido el mismo año que el actual")
# 3 Despliega en la pantalla cuántos años han pasado o faltan.
elif año_diferente < año_actual:
    diferencia = año_actual - año_diferente
    # Si solo ha pasado 1 año, se muestra el mensaje adecuado.
    if diferencia == 1:
        print(f"Ha pasado 1 año desde el año que has introducido")
    else:
        print(f"Han pasado {diferencia} años desde el año que has introducido")
elif año_diferente > año_actual:
    diferencia = año_diferente - año_actual
    # Si solo falta 1 año,se muestra un mensaje adecuado.
    if diferencia == 1:
        print(f"Para llegar a {año_diferente} hace falta 1 año")
    else:
        print(f"Para llegar a {año_diferente} hacen falta {diferencia} años")

print("Ahora ya sabes el resultado gracias por usar la calculadora de años.")
           