def gerar_casos_teste_qa(array):
    """
    Gera todos os casos de teste possíveis para QA de um sistema.
    Recebe uma lista de condições e retorna todos os cenários True/False.

    2ˆn !! Impossível otimizar sem perder combinações

    Args:
        array (list): Lista de condições (strings)
        exemplo array = ['criar_usuario','alterar_usuario','ler_usuario','excluir_usuario']

    return:
        total_casos (int): Total de casos gerados
    """
    n = len(array)
    total_casos = 2**n

    print(f"Sistema QA - Condições: {n}")
    print(f"Total de casos: {total_casos}")

    for i in range(total_casos):
        print(f"Caso {i+1:2d}: ", end="")
        print()

        """
        Posições:  3    2    1    0
        Bits:      0    1    0    1
        Condições: excluir alterar ler criar
        
        Iteração j=0 (condição 'criar_usuario'):
        bit = (5 >> 0) & 1
        5 >> 0 = 5 = 0101 (não move nada)
        0101 & 0001 = 1
        bit = 1 → True
        Imprime: "criar_usuario: True"
        """
        # Para cada condição, verifica o bit correspondente
        for j in range(n):
            # A operação (numero >> posicao) & 1 é o coração do algoritmo, ela "pega" exatamente o bit que precisamos para determinar se aquela condição específica é True ou False.
            bit = (i >> j) & 1
            status = "True " if bit else "False"

            if i > 2:
                exit()
            else:
                print(f"i {i} e j {j} => bit {bit} é {status}")
                """
                Caso 1 (i=0): 0000 → Nenhuma condição ativa
                Caso 2 (i=1): 0001 → Só posição 0 ativa  
                Caso 3 (i=2): 0010 → Só posição 1 ativa
                Caso 4 (i=3): 0011 → Posições 0 e 1 ativas
                Caso 5 (i=4): 0100 → Só posição 2 ativa
                ...
                """

            # print(f"{array[j]}: {status}", end=" | ")

        print()  # Nova linha

    print(f"Gerados {total_casos} casos de teste!")
    return total_casos


# Teste com o exemplo
array = ["criar_usuario", "alterar_usuario", "ler_usuario", "excluir_usuario"]
# array = ["criar_usuario", "alterar_usuario", "ler_usuario", "excluir_usuario", "exportar", "importar"]
gerar_casos_teste_qa(array)