from utilidades import limpar_tela

tipos = (
    "Estudante",
    "Professor",
    "Funcionário"
)

def cadastrar_usuario(usuarios):
    limpar_tela()

    novo_usuario = {
        "codigo": 0,
        "nome": "",
        "tipo": "",
        "vinculo": ""
    }
    while True:
        try:
            codigo = int(input("Informe o código do usuário: "))

            codigo_existe = False

            for usuario in usuarios:
                if usuario["codigo"] == codigo:
                    codigo_existe = True
                    break

            if codigo_existe:
                print("ERRO: Código já cadastrado!")
                input("Pressione Enter para continuar...")
            else:
                break

        except ValueError:
            print("ERRO: Digite um número inteiro!")

    novo_usuario["codigo"] = codigo

    while True:
        nome = input("Informe o nome completo do usuário: ")

        if nome.strip() == "":
            print("ERRO: O nome completo é obrigatório!")
        else:
            break

    novo_usuario["nome"] = nome

    while True:
        for i, tipo in enumerate(tipos, start=1):
            print(f"{i} - {tipo}")

        try:
            opcao = int(input("Escolha o tipo de Usuário: "))

            if 1 <= opcao <= len(tipos):
                novo_usuario["tipo"] = tipos[opcao - 1]
                break
            else:
                print("ERRO: Opção inválida!")

        except ValueError:
            print("ERRO: Digite um número inteiro!")

    while True:
        vinculo = input(
            "Informe o vínculo do usuário (curso, departamento, etc.): "
        )

        if vinculo.strip() == "":
            print("ERRO: O vínculo é obrigatório!")
        else:
            break

    novo_usuario["vinculo"] = vinculo

    usuarios.append(novo_usuario.copy())

    print("Usuário cadastrado com sucesso!")