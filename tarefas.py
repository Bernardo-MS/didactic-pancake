def adicionar_tarefa(nome, descricao, prioridade):
    print('Adicionar tarefa')
    nova_tarefa ={
        'nome': nome,
        'descricao': descricao,
        'prioridade': prioridade
    }
    tarefas.append(nova_tarefa)
    print(f'Tarefa {nome} adicionada com sucesso!')

def remover_tarefas(nome):
      for tarefa in tarefas:
        if tarefa['nome'] == nome:
            tarefas.remove(tarefa)
            print(f"Tarefa '{nome}' removida com sucesso!")
            return
    
def listar_tarefas():
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return
    
    for tarefa in tarefas:
        print(f"\nNome: {tarefa['nome']}")
        print(f"Descrição: {tarefa['descricao']}")
        print(f"Prioridade: {tarefa['prioridade']}")
        print('-' * 30)

def menu():
    print('-'*3,'MENU','-'*3)
    print('1 -Adicionar Tarefa\n''2 -Remover Tarefa\n''3 -Mostrar lista de tarefas\n' '4 -Sair')


tarefas = [
    {
    'nome' : 'arrumar cama',
    'descricao':'Guardar as cobertas e ajeitar a cama',
    'prioridade': 'Media'
    },
    
    {
        'nome':'escovar_dentes',
        'descricao':'Escovar os dentes após as refeições',
        'prioridade': 'Alta'
    },
    
    {
        'nome':'estudar',
        'descricao':'Estudar pelo menos 2horas por dia após chegar em casa',
        'prioridade':'Alta'
    }
]




while True:
    menu()
    opcoes = input('Digite a opção desejada: ')
    
    if opcoes == '4':
        listar_tarefas()
        print('=' * 10, 'LISTA DE TAREFAS ENCERRADA', '=' * 10)
        break 

    elif opcoes == '1':
        adicionar_tarefa(input('Nome da tarefa: '), input('Descrição: '), input('Prioridade: '))
        
    elif opcoes == '2':
        remover_tarefas(input('Digite o nome da tarefa que deseja remover: '))
    
    elif opcoes == '3':
        listar_tarefas()

    


