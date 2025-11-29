# Sistema simples de controle de alimentos
alimentos = []

def cadastrar_alimentos():
    nome = input("Digite o nome do alimento: ")
    vencimento = input("Digite a data de vencimento (AAA/MM/DD): ")
    alimentos.append({'nome': nome, 'vencimento': vencimento})
    print(f"Alimento **{nome}** com vencimento em **{vencimento}** cadastrado com sucesso!")

def listar_alimentos():
    if not alimentos:
        print("Nenhum alimento cadastrado.")
        return
    
    print("\n" + "=" * 30)
    print("📋 Alimentos cadastrados:")
    print("=" * 30)
    
    for alimento in alimentos:
        print(f"Nome: {alimento['nome']}, Vencimento: {alimento['vencimento']}")
        print("-" * 30)

# Execução do programa 
while True:
    menu = "\nEscolha uma opção:\n1 - Cadastrar Alimento\n2 - Listar Alimentos\n3 - Sair\nOpção: "
    opcao = input(menu)
    
    if opcao == '1':
        cadastrar_alimentos()
    elif opcao == '2':
        listar_alimentos()
    elif opcao == '3':
        print("\nSaindo do sistema. Até mais!")
        break 
    else:
        print("\n**Opção inválida.** Por favor, escolha 1, 2 ou 3.")