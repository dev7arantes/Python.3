# cadastro 

# nome do usuário.
nome = input("Digite seu nome: ")

# idade- converter para inteiro.
idade = int(input("Digite sua idade: "))

# altura- converta para decimal.
altura = float(input("Digite sua altura: "))

# solicitar cidade.
cidade = input("Digite sua cidade: ")

#Pergunta referente a emprego no momento-está trabalhando (1 para sim e 0 para não).
trabalhando = bool(int(input("Está trabalhando? 1 para sim, 0 para não: ")))

# resumo do cadastro.
print("Nome: " + str(nome) + " " + str(type(nome)))
print("Idade: " + str(idade) + " " + str(type(idade)))
print("Altura: " + str(altura) + " " + str(type(altura)))
print("Cidade: " + str(cidade) + " " + str(type(cidade)))
print("Trabalhando: " + str(trabalhando) + " " + str(type(trabalhando)))