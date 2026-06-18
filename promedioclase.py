def calcular_promedio(n1,n2,n3):
    promedio=(n1+n2+n3)/3
    return promedio

def estado_estudiante(promedio):
    if promedio>=4.0:
        return "Aprobado"
    else:
        return "Reprobado"
    
nota1=float(input("Ingrese nota 1: "))
nota2=float(input("Ingrese nota 2: "))
nota3=float(input("Ingrese nota 3: "))

promedio=calcular_promedio(nota1,nota2, nota3)
estado= estado_estudiante(promedio)

print("Promedio: ", round(promedio), 1)
print("Estado estudiante: ", estado )