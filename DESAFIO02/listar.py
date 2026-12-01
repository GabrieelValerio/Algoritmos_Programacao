from utilidades import limpar_tela

def listar_livro(livros):
    limpar_tela()
    if not livros:
        print("Nenhum livro cadastrado.")
        input("Pressione Enter para continuar...")
    else:
        print("Lista de livros cadastrados:")
        for livro in livros:
            print(f"""
            =========================
            Código: {livro['codigo']}
            Título: {livro['titulo']}
            Autor: {livro['autor']}
            Categoria: {livro['categoria']}
            Quantidade: {livro['quantidade']}
            Quantidade Total: {livro['quantidade']}
            Quantidade Disponível: {livro['quantidade_disponivel']}
            """)
        input("Pressione Enter para continuar...")

def listar_usuario(usuarios):
    limpar_tela()
    if not usuarios:
        print("Nenhum Usuário cadastrado.")
        input("Pressione Enter para continuar...")
    else:
        print("Lista de Usuários cadastrados:")
        for usuario in usuarios:
            print(f"""
            =========================
            Código: {usuario['codigo']}
            Nome: {usuario['nome']}
            Tipo: {usuario['tipo']}
            Vínculo: {usuario['vinculo']}
            """)
        input("Pressione Enter para continuar...")