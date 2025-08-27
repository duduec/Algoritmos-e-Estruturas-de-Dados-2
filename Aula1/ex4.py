# 4. Simulação de Fila
# Implemente uma fila simples para processar uma sequência de nomes (entrada e saída), mostrando a fila a cada operação.

from collections import deque

fila = deque()  # cria a fila vazia

while True:
    print("\nFila atual:", list(fila))
    opcao = input("Digite um nome para entrar na fila ou 'sair' para remover (fim para encerrar): ")

    if opcao.lower() == "fim":
        break
    elif opcao.lower() == "sair":
        if fila:
            removido = fila.popleft() # remove o primeiro nome da fila
            print(f"{removido} saiu da fila")
        else:
            print("A fila está vazia.")
    else:
        fila.append(opcao) # adiciona o nome ao final da fila