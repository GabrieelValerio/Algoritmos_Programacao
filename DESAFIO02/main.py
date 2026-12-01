from livros import cadastrar_livro
from usuarios import cadastrar_usuario
from listar import listar_livro
from listar import listar_usuario
from consulta import consultar_livro
from consulta import consultar_biblioteca
from emprestimo import realizar_devolucao
from emprestimo import realizar_emprestimo
from utilidades import limpar_tela

livros = []
usuarios = []
emprestimos = []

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
                realizar_emprestimo(livros, usuarios, emprestimos)
            case 6:
                realizar_devolucao(livros, usuarios, emprestimos)
            case 7:
                consultar_livro(livros)
            case 8:
                consultar_biblioteca(livros, usuarios, emprestimos) 
            case _:
                print("Opção inválida, tente novamente!")
                input("Pressione Enter para continuar...")
    except ValueError:
        print("Entrada inválida! Por favor, insira um número.")
        input("Pressione Enter para continuar...")