class Calculadora:
    def sumar(self, numeros):
        return sum(numeros)

    def restar(self, numeros):
        resultado = numeros[0]
        for n in numeros[1:]:
            resultado -= n
        return resultado

    def multiplicar(self, numeros):
        resultado = numeros[0]
        for n in numeros[1:]:
            resultado *= n
        return resultado

    def dividir(self, numeros):
        resultado = numeros[0]
        for n in numeros[1:]:
            if n == 0:
                return "error: division por cero"
            resultado /= n
        return resultado


calc = Calculadora()
salir = False

while not salir:
    print("selecciona una opcion")
    print("1) sumar varios numeros")
    print("2) restar varios numeros")
    print("3) multiplicar varios numeros")
    print("4) dividir varios numeros")
    print("5) salir")

    opcion = int(input("Elige una opcion: "))

    match opcion:
        case 1 | 2 | 3 | 4:
            datos = input("introduce numeros separados por espacio: ")
            numeros = [float(n) for n in datos.split()]

            if len(numeros) < 1:
                print("error: debes ingresar al menos un numero.")
                continue

            match opcion:
                case 1:
                    print(f"Resultado: {calc.sumar(numeros)}")
                case 2:
                    print(f"Resultado: {calc.restar(numeros)}")
                case 3:
                    print(f"Resultado: {calc.multiplicar(numeros)}")
                case 4:
                    print(f"Resultado: {calc.dividir(numeros)}")

        case 5:
            print("adios!")
            salir = True

        case _:
            print("opcion no valida.")
