# 5. Remover Elementos Negativos de Lista
# Dado um vetor/lista de inteiros, escreva um algoritmo que retorna uma nova lista apenas com os números não-negativos. 

def filtrar_nao_negativos(lista):
    nova_lista = [] # cria uma lista vazia para armazenar apenas os números não-negativos

    # percorre cada número da lista original
    for num in lista:
        # verifica se o número é maior ou igual a zero
        if num >= 0:
            nova_lista.append(num) # adiciona o número à nova lista

    return nova_lista

# exemplo de uso
valores = [3, -1, 0, -7, 5, 8, -2] # lista inicial com números positivos e negativos
print("Lista original:", valores) # exibe a lista original 
print("Apenas não-negativos:", filtrar_nao_negativos(valores)) # exibe a lista filtr
