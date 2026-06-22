#Maria Eduarda Santos Ferreira Barbosa Exercício 2
print("Olá professor! Espero que meu exercício esteja correto.")
def verificar_par_impar(vetor): 

    for numero in vetor: 

        if numero % 2 == 0: 
            print(numero, "- Par") 

        else: 
            print(numero, "- Ímpar")  

NUM = [] 
for i in range(15): 

    valor = int(input(f"Digite o {i+1}º número: ")) 

    NUM.append(valor) 

verificar_par_impar(NUM) 