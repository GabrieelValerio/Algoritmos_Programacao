from livros import cadastrar_livro
from usuarios import cadastrar_usuario
from listar import listar_livro
from listar import listar_usuario
from utilidades import limpar_tela

livros = []
usuarios = []

conf = True

while conf:
    limpar_tela()
    print('''BiblioPy
          
        1 - Cadastrar livro
        2 - Cadastrar usuário
        3 - Listar livros
        4 - Listar usuários
        5 - Realizar empréstimo
        6 - Realizar devolução
        7 - Consultar situação de um livro
        8 - Consultar resumo da biblioteca
        0 - Encerrar aplicação
        Informe a opção desejada:''')
    try:
        x = int(input())
        match x:
            case 0:
                print("Encerrando aplicação...")
                conf = False
            case 1:
                cadastrar_livro(livros)
            case 2:
                cadastrar_usuario(usuarios)
            case 3:
                listar_livro(livros)
            case 4:
                listar_usuario(usuarios)
            case 5:
                print("Realizar empréstimo selecionado.")
                # Adicione aqui a lógica para realizar empréstimo
            case 6:
                print("Realizar devolução selecionado.")
                # Adicione aqui a lógica para realizar devolução
            case 7:
                print("Consultar situação de um livro selecionado.")
                # Adicione aqui a lógica para consultar situação de um livro
            case 8:
                print("Consultar resumo da biblioteca selecionado.")
                # Adicione aqui a lógica para consultar resumo da biblioteca
            case _:
                print("Opção inválida, tente novamente!")
    except ValueError:
        print("Entrada inválida! Por favor, insira um número.")