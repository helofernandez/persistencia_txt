 # 1. Menu Interativo (Estrutura Condicional)
print("\n=== MENU DE JOGADORES ===")
print("1 - Ver Jogadores Cadastrados")
print("2 - Sair")

opcao = input("Escolha uma opção: ")

if opcao == "1":
    print("\n--- Lista de Jogadores ---")
    # 2. Ler dados armazenados no arquivo TXT
    try:
        arquivo = open("jogadores.txt", "r")
        conteudo = arquivo.read()
        arquivo.close()

        # 3. Exibir informações no terminal
        if conteudo == "":
            print("Nenhum jogador cadastrado ainda.")
        else:
            print(conteudo)
    except FileNotFoundError:
        print("Nenhum jogador cadastrado ainda (arquivo não encontrado).")

elif opcao == "2":
    print("Saindo do programa...")

else:
    print("Opção inválida! Escolha 1 ou 2.")