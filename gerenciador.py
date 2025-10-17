tarefas = []
concluidas = []

def menu():
    while True:
        print("1. Adicionar tarefa: ")
        print("2. Editar tarefa: ")
        print("3. Remover tarefa: ")
        print("4. Concluir tarefa: ")
        print("5. Visualizar tarefas: ")
        print("6. Sair: ")
        opcao = int(input("Qual opção deseja seguir? "))
        if opcao == 1:
            adicionar_tarefa()
        elif opcao == 2:
            editar_tarefa()
        elif opcao == 3:
            remover_tarefa()
        elif opcao == 4:
            concluir_tarefa()
        elif opcao == 5:
            visualizar_tarefas()
        elif opcao == 6:
            print("Saindo...")
            break
        else:
            print("Resposta inválida.")

def adicionar_tarefa():
    descricao = input("Descrição da tarefa: ")
    while True:
        try:
            relevancia = int(input("Relevância (1 a 5): "))
            if 1 <= relevancia <= 5:
                break
            else:
                print("Relevância tem que estar entre 1 e 5.")
        except ValueError:
            print("Digite um número válido.")
    
    while True:
        try:
            tempo = int(input("Tempo estimado (em minutos): "))
            break
        except ValueError:
            print("Digite um número válido.")
    tarefas.append([descricao, relevancia, tempo])
    
def editar_tarefa():
    listar_tarefas()
    try:
        i = int(input("Qual o número da tarefa que deseja editar? ")) -1
        if 0 <= i < tamanho_tarefas():
            edit_1 = input("Deseja alterar a descrição? ").lower().strip()
            if edit_1 == "sim":
                descricao_nova = input("Digite a nova descrição: ")
                tarefas[i][0] = descricao_nova
            edit_2 = input("Deseja alterar a relevância? ")
            if edit_2 == "sim":
                relevancia_nova = int(input("Digite a relevância: "))
                tarefas[i][1] = relevancia_nova
            edit_3 = input("Deseja alterar o tempo estimado? ")
            if edit_3 == "sim":
                tempo_novo = int(input("Digite o tempo em minutos: "))
                tarefas[i][2] = tempo_novo
            print("Tarefa editada")
    except ValueError:
        print("Resposta inválida")

def remover_tarefa():
    listar_tarefas()
    try:
        i = int(input("Digite o número da tarefa que deseja remover: ")) -1
        if 0 <= i < tamanho_tarefas():
    	    tarefas.pop(i)
    	    print("removido")
        else:
            print("resposta inválida")
    except ValueError:
        print("Resposta inválida")
        
def concluir_tarefa():
    listar_tarefas()
    try:
        i = int(input("Qual tarefa você concluiu? ")) -1
        if 0 <= i < tamanho_tarefas():
            tarefa = tarefas.pop(i)
            concluidas.append(tarefa)
        else:
            print("Resposta inválida.")
    except ValueError:
        print("Resposta inválida")
    
def visualizar_tarefas():
    print("1. Tarefas pendentes.")
    print("2. tarefas concluídas. ")
    resposta = int(input("Qual opção deseja seguir? "))
    if resposta == 1:
        for i in tarefas:
            print(i)
    elif resposta == 2:
        for i in concluidas:
            print(i)
    else:
        print("resposta inválida")
    
def listar_tarefas():
    if tarefas != []:
        for i in tarefas:
            print(i)
    else:
        print("Não possui tarefas")
        
def tamanho_tarefas():
    contador = 0
    for i in tarefas:
        contador += 1
    return contador

menu()


