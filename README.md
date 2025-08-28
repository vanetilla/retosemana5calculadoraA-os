# retosemana5calculadoraA-os
Se pideal usuario agregar el año actual y un año distinto y se hace la operacion sumando o restando la diferencia de años entre ambas cantidades
#Agregue un mensaje de bienvenidad
print("¡¡ Hola bienvenido a la calculadora de diferencia de años !!")

# Se usa un bucle 'while True' para que el programa siga pidiendo el año
# hasta que el usuario ingrese un valor valido.
while True:
    try:
        # 1. Solicita al usuario el año actual y un año cualquiera.
        año_actual = int(input("Introduce el año actual: "))
        año_diferente = int(input("Introduce otro año para calcular: "))

        # Si las conversiones a 'int' fueron exitosas, se sale del bucle
        break
    except ValueError:
        # Si ocurre un 'ValueError' (porque se introdujo un valor no numerico),
        # se muestra un mensaje de error y el bucle continua.
        print("Error: Por favor, introduce un año valido usando solo numeros.")

# 2 Notifica si se ha ingresado dos veces el mismo año.
if año_ingresado == año_actual:
    print("Has introducido el mismo año que el actual.")
# 3 Despliega en la pantalla cuantos años han pasado o faltan.
elif año_diferente < año_actual:
    diferencia = año_actual - año_diferente
    # Si solo ha pasado 1 año, se muestra el mensaje adecuado.
    if diferencia == 1:
        print(f"Ha pasado 1 año desde el año que has introducido.")
    else:
        print(f"Han pasado {diferencia} años desde el año que has introducido.")
elif año_diferente > año_actual:
    diferencia = año_diferente - año_actual
    # Si solo falta 1 año, se muestra el mensaje adecuado.
    if diferencia == 1:
        print(f"Para llegar a {año_diferente} hace falta 1 año")
    else:
        print(f"Para llegar a {año_diferente} hacen falta {diferencia} años.")
#Termino agregando un mensaje de agradecimiento.
print("Ahora ya sabes el resultado gracias por usar la calculadora de años.")
