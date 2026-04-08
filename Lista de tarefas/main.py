import json
import os 

LISTA = 'lista.json'
#Checa se a lista existe, senão, cria uma vazia
if not os.path.exists(LISTA):
    with open(LISTA, "w") as f:
        json.dump([], f)

    #Crud
#C - Salva/Cria a lista
def criartarefas(dados):
    with open(LISTA, "w") as f:
        json.dump(dados, f, indent=4)

#R - lê e retorna a lista
def listartarefas():    
        with open(LISTA, "r") as f:
            return json.load(f)

    #Repetição de código:
def opcaowhile(qtde):

    quantia = qtde
    numeros=[]
    for i in range (quantia):
        numeros.append(quantia)
        i+=1
        quantia-=1
    numeros.append(quantia)

    while True:
        try:
            opcao = int(input())
            if opcao in numeros:
                break
            else:
                print('Opção inválida!')
        except ValueError:
            print('Digite um número válido!')
    return opcao

def superiorpagina():
    print('''
    =============================
    Sistema de lista de tarefas
    =============================
    Selecione uma tarefa para
    marcá-la como executada.
    0-) Sair''')


    #limpar tela
def clrterminal():
    os.system('cls' if os.name == 'nt' else 'clear')

    #Função principal
def main():

    clrterminal()

    print('''
    =============================
    Sistema de lista de tarefas
    =============================
    0-) Sair
    1-) Começar
    2-) Adicionar/Remover/Editar/Reset
    =============================
''')

    qtde = 2
    opcao = opcaowhile(qtde)

    if opcao == int(opcao):
        if opcao == 1: 
            listadetarefas()
            
        elif opcao == 2:
            configlista()
            
        elif opcao == 0:
            return                

    #Código prático
def listadetarefas():

    clrterminal()

    superiorpagina()
    tarefas = listartarefas()
    i=1
    existente = []
    
    if not tarefas:
        print("\n    !!!-) Nada cadastrado. (-!!!\n")   
    
    else:
        #enumera as tarefas incompletas e acrescenta o número a elas e adiciona a lista "existente"
        for u, tarefa in enumerate(tarefas, 1):
            if tarefa["situacao"] == "Incompleto":
                print(f"    {i}-) {tarefa['tarefa']}")
                i=i+1
                existente.append(tarefa['tarefa'])

        print("    =============================")
        qtde = len(existente)
        opcao = opcaowhile(qtde)
        if opcao == 0:
            main()
        else:
            opcao = opcao - 1 #isso evita o conflito se o usuario quiser sair (0) ou usar opção "1", que em tese é 0
        completar = existente[opcao] #busca na lista o nome da tarefa e retorna ela

        for t in range(len(tarefas)): #Isso faz uma leitura de todas as tarefas e se a tarefa for igual a selecionada na lista existente, marca como completa 
            if completar == tarefas[t]['tarefa']:
                break
        
            
        tarefas[t]['situacao'] = "Completo"

        criartarefas(tarefas) #salva o processo

    main()

def configlista():
    clrterminal()

    print('''
    =============================
    Sistema de lista de tarefas
    =============================
    0-) Sair
    1-) Adicionar Tarefa
    2-) Editar Tarefa
    3-) Deletar Tarefa
    4-) Resetar tarefas
    =============================
    ''')

    qtde = 4
    opcao = opcaowhile(qtde)
    
    if opcao == 1:

        clrterminal()


        tarefas = listartarefas() #criacao de uma nova tarefa
        tarefa = input("Digite o conteúdo da tarefa:\n")
        situacao = 'Incompleta'

        dados = {
            'tarefa': tarefa,
            'situacao': situacao
        }
        
        
        tarefas.append(dados)
        criartarefas(tarefas)

        main()
        
    elif opcao == 2:
            
        clrterminal()

        tarefas = listartarefas()
        superiorpagina()
        
        tarefas = listartarefas()

        i=1 #alteraçãoo de tarefas
        if not tarefas:
            print("\n    !!!-) Nada cadastrado. (-!!!\n")   
            print("    =============================")
    
        else:
            
            for u, tarefa in enumerate(tarefas, 1):
                print(f"    {i}-) {tarefa['tarefa']}")
                i=i+1
            print("    =============================")
            
            qtde = len(tarefas)
            opcao = opcaowhile(qtde)
            if opcao == 0: #evitar erro entre a opcao 0 e a len(0)
                main()
            else:
                opcao = opcao - 1
            novatarefa = input("    Escreva o novo conteúdo da tarefas:\n")

            tarefas[opcao]['tarefa'] = novatarefa #aqui é um processo semelhante ao listadetarefas(), só que mais simples já que mostra todas as tarefas 

            print(f"{tarefas[opcao]['tarefa']} Alterado!")
                
            criartarefas(tarefas)
            

        main()

    elif opcao == 3:
        
        
        clrterminal()
        superiorpagina()
        tarefas = listartarefas()

        i=1
        if not tarefas:
            print("\n    !!!-) Nada cadastrado. (-!!!\n")   
            print("    =============================")
    
        else:
            
            for u, tarefa in enumerate(tarefas, 1):
                print(f"    {i}-) {tarefa['tarefa']}")
                i=i+1
            print("    =============================")
            
            qtde = len(tarefas)
            opcao = opcaowhile(qtde)
            if opcao == 0: #opcao 0 e opcao 1 que é na verdade len(0)
                main()
            else:
                opcao = opcao - 1

            removido = tarefas.pop(opcao) #aqui também é um processo semelhante ao listadetarefas(), só apaga a tarefa

            print(f"{removido['tarefa']} removido!")
                
            criartarefas(tarefas)

        main()

    
    elif opcao == 4:

        
        clrterminal()

        reset = []    
        tarefas = listartarefas()

        for t, tarefa in enumerate (tarefas, 0): #aqui lista todas as tarefas e atribui "Incompleto" a cada uma
            tarefas[t]['situacao'] = "Incompleto"    
            reset.append(tarefas[t]['tarefa'])  
        print(f"As tarefas {reset} foram Resetadas.") #Achei melhor colocar as tarefas na lista pro usuário saber quais tarefas existem no sistema
        
        criartarefas(tarefas)
        main()

    elif opcao == 0:
        main() #volta
                

main() #chamada da função principal