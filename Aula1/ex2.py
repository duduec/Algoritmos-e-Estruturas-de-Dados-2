# 2. Substituição de Caracteres em String
# Função que recebe uma string e retorna a mesma string com todas as vogais substituídas por '*'.

def substituir_vogais_por_asterisco(s):
    nova_string = ""  # inicializa uma nova string vazia
    for char in s:
        if char in "aeiouAEIOU":  # verifica se o caractere é uma vogal
            nova_string += "*"  # substitui a vogal por '*'
        else:
            nova_string += char  # mantém o caractere original se não for vogal
    return nova_string

entrada = input("Digite uma palavra: ")
resultado = substituir_vogais_por_asterisco(entrada)
print(f"Palavra com vogais substituídas: {resultado}")
