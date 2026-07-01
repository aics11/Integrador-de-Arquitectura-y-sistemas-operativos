def calcular_promedio(notas):
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)

def main():
    print("=" * 40)
    print("   CALCULADORA DE PROMEDIOS")
    print("=" * 40)
    notas = []
    print("\nIngresa las notas (escribe fin para terminar):")
    while True:
        entrada = input("Nota: ")
        if entrada.lower() == "fin":
            break
        try:
            nota = float(entrada)
            if 0 <= nota <= 10:
                notas.append(nota)
            else:
                print("La nota debe estar entre 0 y 10.")
        except ValueError:
            print("Ingresa un numero valido.")
    if len(notas) == 0:
        print("\nNo ingresaste ninguna nota.")
    else:
        promedio = calcular_promedio(notas)
        print("\n" + "=" * 40)
        print("Notas: " + str(notas))
        print("Promedio: " + str(round(promedio, 2)))
        if promedio >= 6:
            print("Resultado: APROBADO")
        else:
            print("Resultado: DESAPROBADO")
        print("=" * 40)

main()
