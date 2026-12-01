from utilidades import limpar_tela

def consultar_livro(livros):
    limpar_tela()
    codigo_consulta = int(input("Informe o código do livro que deseja consultar: "))
    livro_encontrado = None

    for livro in livros:
        if livro.get("codigo") == codigo_consulta:
            livro_encontrado = livro
            break

    if livro_encontrado:
        quantidade_emprestada = livro_encontrado['quantidade'] - livro_encontrado['quantidade_disponivel']
        print(f"""
              Código: {livro_encontrado['codigo']}
              Título: {livro_encontrado['titulo']}
              Autor: {livro_encontrado['autor']}
              Categoria: {livro_encontrado['categoria']}
              Quantidade Total: {livro_encontrado['quantidade']}
              Quantidade Disponível: {livro_encontrado['quantidade_disponivel']}
              Quantidade Emprestada: {quantidade_emprestada} """)    
    else:
        print("Nenhum livro encontrado com o código informado.")
    input("Pressione Enter para continuar...")

def consultar_biblioteca(livros, usuarios, emprestimos):
    limpar_tela()

    quantidade_total_livros = len(livros)
    quantidade_total_usuarios = len(usuarios)
    quantidade_total_emprestimos = len(emprestimos)
    quantidade_total_disponiveis = sum(livro['quantidade_disponivel'] for livro in livros)
    quantidade_total_emprestados = sum(
        livro['quantidade'] - livro['quantidade_disponivel'] for livro in livros
    )

    print(f"""
    Resumo Geral da Biblioteca:
    ============================
    Quantidade total de livros cadastrados: {quantidade_total_livros}
    Quantidade total de usuários cadastrados: {quantidade_total_usuarios}
    Quantidade total de empréstimos ativos: {quantidade_total_emprestimos}
    Quantidade total de exemplares disponíveis: {quantidade_total_disponiveis}
    Quantidade total de exemplares emprestados: {quantidade_total_emprestados}
    """)
    
    input("Pressione Enter para continuar...")