lista_tarefas = []

def mostrar_menu():
    print("\n--- Menu Principal ---")
    print("1.(Adicionar tarefa)")
    print("2.(Listar tarefas)")
    print("3.(Marcar tarefa como concluída)")
    print("4.(Excluir tarefa)")
    print("5. Sair")

while True:
    mostrar_menu()
    escolha = input("Digite sua escolha: ")

    if escolha == '1':
        tarefas = str(input('Qual tarefa vc quer adicionar? ')).title().strip()
        descricao = str(input('Adicione uma descrição a sua tarefa: ')).strip()
        status = False
        lista_tarefas.append([tarefas, descricao, status])

    if escolha == '2':
        if not lista_tarefas:
            print("Nenhuma tarefa cadastrada.")
        else:
            for indice, tarefa in enumerate(lista_tarefas, start=1):
                nome = tarefa[0]
                descricao = tarefa[1]
                status = tarefa[2]
                status_texto = "✔ Concluída" if status else "❌ Pendente"

                print(f"{indice}. {nome}")
                print(f"   Descrição: {descricao}")
                print(f"   Status: {status_texto}\n")

    if escolha == '3':
        if not lista_tarefas:
            print("Nenhuma tarefa cadastrada.")
        else:
            try:
                conclusao = input('Qual tarefa voce deseja concluir? (número da tarefa) ')
                numero = int(conclusao) - 1
            except ValueError:
                print("Número inválido. Digite apenas números.")
                continue

            if numero < 0 or numero >= len(lista_tarefas):
                print("Número inválido.")
                continue

            if lista_tarefas[numero][2] == True:
                print('Essa tarefa já está concluída')
            else:
                lista_tarefas[numero][2] = True
                print('Tarefa Concluída com sucesso!')

    if escolha == '4':
        if not lista_tarefas:
            print("Nenhuma tarefa cadastrada.")
        else:
            try:
                conclusao = input('Qual tarefa voce deseja excluir? (número da tarefa) ')
                numero = int(conclusao) - 1
            except ValueError:
                print("Número inválido. Digite apenas números.")
                continue

            if numero < 0 or numero >= len(lista_tarefas):
                print("Número inválido.")
                continue

            confirmacao = str(
                input('Voce tem certeza que deseja excluir essa tarefa? (sim/nao) ')
            ).lower().strip()

            if confirmacao == 'sim':
                lista_tarefas.pop(numero)
                print("Tarefa excluída com sucesso!")
            else:
                print("Exclusão cancelada.")

    if escolha == '5':
        break
