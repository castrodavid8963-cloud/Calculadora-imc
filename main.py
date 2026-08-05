#Funcion para pedir texto con validacion para que no este vacio
def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip()

        if texto == "":
            print("El campo no puede estar vacío.")
        else:
            return texto

#Funcion para pedir un numero decimal con validacion para que sea mayor a 0
def pedir_decimal(mensaje):
    while True:
        try:
            numero = float(input(mensaje))

            if numero < 0:
                print("El número no puede ser negativo.")
            elif numero == 0:
                print("El número debe ser mayor que 0.")
            else:
                return numero

        except ValueError:
            print("Entrada no válida. Debes ingresar un número decimal.")

#Funcion para pedir un numero entero con validacion para que sea mayor a 0
def pedir_entero(mensaje):
    while True:
        try:
            numero = int(input(mensaje))

            if numero < 0:
                print("El número no puede ser negativo.")
            elif numero == 0:
                print("El número debe ser mayor que 0.")
            else:
                return numero

        except ValueError:
            print("Entrada no válida. Debes ingresar un número entero.")

#Funcion para calcular el IMC
def calcular_imc(peso, estatura):
    return round(peso / (estatura ** 2), 2)

#Funcion para clasificar el IMC con resultados descriptivos
def clasificar_imc(imc):
    if imc < 18.5:
        return "Bajo peso: tu IMC indica que estás por debajo del rango considerado saludable."
    elif imc < 25:
        return "Peso normal: tu IMC se encuentra dentro del rango considerado saludable."
    elif imc < 30:
        return "Sobrepeso: tu IMC está por encima del rango saludable recomendado."
    elif imc < 35:
        return "Obesidad grado I: tu IMC indica obesidad leve."
    elif imc < 40:
        return "Obesidad grado II: tu IMC indica obesidad moderada."
    else:
        return "Obesidad grado III: tu IMC indica obesidad severa."

#Funcion para mostrar los resultados
def mostrar_resultados(
    nombre,
    apellido_paterno,
    apellido_materno,
    edad,
    peso,
    estatura,
    imc,
    clasificacion
):
    print("\n========== RESULTADOS ==========")
    print("Nombre:", nombre, apellido_paterno, apellido_materno)
    print("Edad:", edad, "años")
    print("Peso:", peso, "kg")
    print("Estatura:", estatura, "m")
    print("IMC:", imc)
    print("Clasificación del IMC:", clasificacion)
    print("\n¡Gracias por utilizar la calculadora de IMC!")

# Función principal
def main():
    print("====================================")
    print("     CALCULADORA DE IMC")
    print("====================================")
    print("Ingrese la siguiente información.\n")

    nombre = pedir_texto("Ingrese su nombre: ")
    apellido_paterno = pedir_texto("Ingrese su apellido paterno: ")
    apellido_materno = pedir_texto("Ingrese su apellido materno: ")

    edad = pedir_entero("Ingrese su edad: ")

    peso = pedir_decimal("Ingrese su peso (kg): ")
    estatura = pedir_decimal("Ingrese su estatura (m): ")

    imc = calcular_imc(peso, estatura)
    clasificacion = clasificar_imc(imc)

    mostrar_resultados(
        nombre,
        apellido_paterno,
        apellido_materno,
        edad,
        peso,
        estatura,
        imc,
        clasificacion
    )


if __name__ == "__main__":
    main()