# 1. Contar Dígitos Pares
# Escreva um algoritmo que, dado um número inteiro, retorna a quantidade de dígitos pares existentes nele.

def contar_digitos_pares(numero):
    # converte o número para string e percorre cada caractere
    # a função sum conta quantos dígitos são pares, ou seja, quando o resto da divisão por 2 for igual a 0
    # a função isdigit garante que o caractere seja um número e não um sinal
    return sum(1 for d in str(numero) if d.isdigit() and int(d) % 2 == 0)

numero = int(input("Digite um número inteiro: "))
quantidade = contar_digitos_pares(numero)
print(f"Existem {quantidade} número(s) par(es).")