from utilidades import limpar_tela

def realizar_emprestimo(livros, usuarios, emprestimos):
    limpar_tela()

    print("Livros disponíveis para empréstimo:")
    for livro in livros:
        print(f"""  Código: {livro['codigo']}
              Título: {livro['titulo']}
              Disponíveis: {livro['quantidade_disponivel']}
              =======================================""")

    codigo_livro = int(input("Informe o código do livro que deseja emprestar: "))
    livro_encontrado = None

    for livro in livros:
        if livro.get("codigo") == codigo_livro:
            livro_encontrado = livro
            break

    if not livro_encontrado:
        print("Livro não encontrado.")
        input("Pressione Enter para continuar...")
        return

    if livro_encontrado['quantidade_disponivel'] <= 0:
        print("Este livro não possui exemplares disponíveis.")
        input("Pressione Enter para continuar...")
        return

    codigo_usuario = int(input("Informe o código do usuário que deseja realizar o empréstimo: "))
    usuario_encontrado = None

    for usuario in usuarios:
        if usuario.get("codigo") == codigo_usuario:
            usuario_encontrado = usuario
            break

    if not usuario_encontrado:
        print("Usuário não encontrado.")
        input("Pressione Enter para continuar...")
        return

    try:
        dias = int(input("Informe a quantidade de dias para o empréstimo: "))
        if dias <= 0:
            print("A quantidade de dias deve ser maior que 0.")
            input("Pressione Enter para continuar...")
            return
    except ValueError:
        print("Quantidade de dias inválida.")
        input("Pressione Enter para continuar...")
        return

    livro_encontrado['quantidade_disponivel'] -= 1
    emprestimos.append({
        'codigo_usuario': codigo_usuario,
        'codigo_livro': codigo_livro,
        'dias': dias
    })
    print("Empréstimo realizado com sucesso!")

    input("Pressione Enter para continuar...")

def realizar_devolucao(livros, usuarios, emprestimos):
    limpar_tela()

    codigo_usuario = int(input("Informe o código do usuário que deseja devolver o livro: "))
    usuario_encontrado = None

    for usuario in usuarios:
        if usuario.get("codigo") == codigo_usuario:
            usuario_encontrado = usuario
            break

    if not usuario_encontrado:
        print("Usuário não encontrado.")
        input("Pressione Enter para continuar...")
        return

    codigo_livro = int(input("Informe o código do livro que deseja devolver: "))
    livro_encontrado = None

    for livro in livros:
        if livro.get("codigo") == codigo_livro:
            livro_encontrado = livro
            break

    if not livro_encontrado:
        print("Livro não encontrado.")
        input("Pressione Enter para continuar...")
        return

    emprestimo_encontrado = None
    for emprestimo in emprestimos:
        if emprestimo['codigo_usuario'] == codigo_usuario and emprestimo['codigo_livro'] == codigo_livro:
            emprestimo_encontrado = emprestimo
            break

    if not emprestimo_encontrado:
        print("Não existe um empréstimo correspondente para este usuário e livro.")
        input("Pressione Enter para continuar...")
        return

    emprestimos.remove(emprestimo_encontrado)
    livro_encontrado['quantidade_disponivel'] += 1
    print("Devolução registrada com sucesso!")
    input("Pressione Enter para continuar...")