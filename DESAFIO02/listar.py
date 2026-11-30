from utilidades import limpar_tela

def listar_livro(livros):
    limpar_tela()
    if not livros:
        print("Nenhum livro cadastrado.")
        input("Pressione Enter para continuar...")
    else:
        print("Lista de livros cadastrados:")
        for livro in livros:
            print(f"=========================\n Código: {livro['codigo']}\n Título: {livro['titulo']}\n Autor: {livro['autor']}\n Categoria: {livro['categoria']}\n Quantidade: {livro['quantidade']}\n Quantidade Total: {livro['quantidade']}\n Quantidade Disponível: {livro['quantidade_disponivel']}", )
        input("Pressione Enter para continuar...")

def listar_usuario(usuarios):
    limpar_tela()
    if not usuarios:
        print("Nenhum Usuário cadastrado.")
        input("Pressione Enter para continuar...")
    else:
        print("Lista de Usuários cadastrados:")
        for usuario in usuarios:
            print(f"=========================\n Código: {usuario['codigo']}\n Nome: {usuario['nome']}\n Tipo: {usuario['tipo']}\n Vínculo: {usuario['vinculo']}", )
        input("Pressione Enter para continuar...")