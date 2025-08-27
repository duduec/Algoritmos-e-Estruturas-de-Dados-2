# 3. Reversão com Pilha
# Usando a estrutura de pilha, crie uma função que inverta uma palavra digitada pelo usuário.

def inverter_palavra(palavra):
    pilha = [] # cria uma pilha vazia

    # empilha cada letra
    for letra in palavra:
        pilha.append(letra)

    invertida = ""
    # desempilha cada letra (invertendo a ordem)
    while pilha:
        invertida += pilha.pop()

    return invertida

# entrada do usuário
texto = input("Digite uma palavra: ")
print("Palavra invertida:", inverter_palavra(texto))