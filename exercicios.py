# EXERCÍCIO 1

# Preencha um dicionário com as informações de 5 pessoas.
# Utilize o cpf da pessoa como chave e o nome como valor
# Solicite os dados ao usuário

pessoas = {}
for i in range(5):
    cpf = input("Digite o cpf: ")
    nome = input("Digite seu  nome: ")
    pessoas[cpf] = nome
print(pessoas)


# EXERCÍCIO 2

# Preencha um dicionário com as informações de 5 produtos
# Utilize o nome do produto como chave e o preço como valor
# Solicite os dados ao usuário
# Percorra o dicionário e exiba o nome dos produtos com preço superior a R$50.00

produtos = {}
for i in range(5):
    nome_produto = input("Digite o nome do produto: ")
    preco = float(input("Digite o preço: "))
    produtos[nome_produto] = preco
for chave, valor in produtos.items():
    if valor > 50:
        print(f"O produto {chave} tem valor acima de R$50,00")


# EXERCÍCIO 3

# Preencha um dicionário com os dados de 5 alunos
# Utilize o RM do aluno como chave e uma lista de 3 notas como valor
# Solicite os dados ao usuário
# Percorra o dicionário e exiba a média de cada aluno

# Coleta as informações do aluno
alunos = {}
for i in range(5):
    notas = []
    rm = input("Digite seu RM: ")
    for i in range(3):
        nota1 = float(input(f"Informe a {i + 1} nota: "))
        notas.append(nota1)
    alunos[rm] = notas

# Calcula a média das notas de cada aluno

for rm, notas in alunos.items():
    soma = sum(notas)  #Soma as notas dos alunos
    media = soma / len(notas)  #Calcula a média
    print(f"A média do aluno {rm} é: {media:.2f}")