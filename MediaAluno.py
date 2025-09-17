# Armazena as notas
notas = []

# função para repetição de input de notas
while True:
    nota = int(input("Digite a nota do aluno: "))
    notas.append(nota)

    desejaInserirMais = input("Deseja inserir outra nota? (s/n): ").lower()
    if desejaInserirMais != "s":
        break
    
# calcula a medio do aluno
mediaAluno = sum(notas) / len(notas)

# printa as notas e a media do aluno
print("Notas digitadas: ", notas)
print("Média do aluno: ", mediaAluno)

# verifica se o aluno foi aprovado ou não
if mediaAluno >= 7:
    print("Aluno está aprovado!")
else:
    print("Aluno está reprovado!")