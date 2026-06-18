while True:
    try:
        promedio1=float(input("Ingrese su nota 1: "))
        if promedio1<0:
            print("No puede ser negativo")
        else:
            break
    except ValueError:
        print("Ingrese un valor valido")

while True:
        try:
            promedio2=float(input("Ingrese su nota 2: "))
            if promedio2<0:
                print("No puede ser negativo")
            else:
                break
        except ValueError:
            print("Ingrese un numero valido")

while True:
    try:
        promedio3=float(input("Ingrese su nota 3: "))
        if promedio3<0:
            print("No puede ser negativo")
        else:
            break
    except ValueError:
        print("Ingrese un numero valido")

def promedio(a,b,c):
    return (a+b+c)/3

resultado=promedio(promedio1,promedio2,promedio3)
print(f"Su promedio es {resultado:.2f}")
if resultado<4.0:
    print("Reprobado")
else:
    print("Aprobado")