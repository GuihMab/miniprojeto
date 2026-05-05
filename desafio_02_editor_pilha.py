pilha = []

while True:
    print("\nEDITOR DE TEXTO")
    print("[1] - Digitar palavra")
    print("[2] - Desfazer última palavra")
    print("[3] - Mostrar texto")
    print("[4] - Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        palavra = input("Digite uma palavra: ").strip()
        if palavra == "":
            print("Nenhuma palavra digitada!")
        else:
            pilha.append(palavra)
            print("Palavra adicionada:", palavra)

    elif opcao == "2":
        if len(pilha) == 0:
            print("Nada para desfazer! A pilha está vazia.")
        else:
            removida = pilha.pop()
            print("Palavra removida:", removida)

    elif opcao == "3":
        if len(pilha) == 0:
            print("Texto atual: (vazio)")
        else:
            texto = ""
            for palavra in pilha:
                texto = texto + palavra + " "
            print("Texto atual:", texto.strip())

    elif opcao == "4":
        print("Encerrando editor.")
        break

    else:
        print("Opção inválida! Digite 1, 2, 3 ou 4.")