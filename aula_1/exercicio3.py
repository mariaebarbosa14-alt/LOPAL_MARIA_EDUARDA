#Maria Eduarda Santos Ferreira Barbosa Exercício 3
print("Olá professor! Espero que meu exercício esteja correto.")
def reajustar_salarios(salarios): 

    novos_salarios = [] 

    for salario in salarios: 
        novo = salario * 1.08 

        novos_salarios.append(novo) 

    return novos_salarios

nomes = [] 
salarios = [] 

for i in range(20): 

    nome = input("Nome: ") 
    salario = float(input("Salário: ")) 

    nomes.append(nome) 
    salarios.append(salario) 

novos = reajustar_salarios(salarios)

for i in range(20): 

    print(i + 1, "-", nomes[i], "- R$", round(novos[i], 2)) 