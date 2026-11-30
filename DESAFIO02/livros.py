from utilidades import limpar_tela

categorias = (
    "Romance",
    "Ficção",
    "Fantasia",
    "Suspense",
    "Terror",
    "Biografia",
    "Acadêmico",
    "História"
)

def cadastrar_livro(livros):
    limpar_tela()

    novo_livro = {
        "codigo": 0,
        "titulo": "",
        "autor": "",
        "categoria": "",
        "quantidade": 0,
        "quantidade_disponivel": 0
    }

    while True:
        try:
            codigo = int(input("Informe o código do livro: "))

            codigo_existe = False

            for livro in livros:
                if livro["codigo"] == codigo:
                    codigo_existe = True
                    break

            if codigo_existe:
                print("ERRO: Código já cadastrado!")
            else:
                break

        except ValueError:
            print("ERRO: Digite um número inteiro!")

    novo_livro["codigo"] = codigo

    while True:
        titulo = input("Informe o título do livro: ")

        if titulo.strip() == "":
            print("ERRO: O título é obrigatório!")
        else:
            break

    novo_livro["titulo"] = titulo

    while True:
        autor = input("Informe o nome do autor: ")

        if autor.strip() == "":
            print("ERRO: O nome do autor é obrigatório!")
        else:
            break

    novo_livro["autor"] = autor

    while True:
        try:
            quantidade = int(
                input("Informe a quantidade total de exemplares: ")
            )

            if quantidade > 0:
                break
            else:
                print("ERRO: A quantidade deve ser maior que zero!")

        except ValueError:
            print("ERRO: Digite um número inteiro!")

    while True:
        for i, categoria in enumerate(categorias, start=1):
            print(f"{i} - {categoria}")

        try:
            opcao = int(input("Escolha a categoria do livro: "))

            if 1 <= opcao <= len(categorias):
                novo_livro["categoria"] = categorias[opcao - 1]
                break
            else:
                print("ERRO: Opção inválida!")

        except ValueError:
            print("ERRO: Digite um número inteiro!")

    novo_livro["quantidade"] = quantidade
    novo_livro["quantidade_disponivel"] = quantidade

    livros.append(novo_livro.copy())

    print("Livro cadastrado com sucesso!")