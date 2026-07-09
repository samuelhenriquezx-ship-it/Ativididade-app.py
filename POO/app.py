from modelos.restaurante import Restaurante
from modelos.cardapio.prato import Prato
from modelos.cardapio.bebida import Bebida
from modelos.avaliacao import Avaliacao


def seed_dados():
    dados = [
        ("Irie Jerk House", "JAMAICANA"),
        ("Reggae Kitchen", "JAMAICANA"),
        ("Caribbean Spice", "JAMAICANA"),
        ("Sabor Caseiro", "BRASILEIRA"),
        ("Boteco da Esquina", "BRASILEIRA"),
        ("Feijoada da Vovó", "BRASILEIRA"),
        ("Sabores da África", "AFRICANA"),
        ("Baobá Restaurante", "AFRICANA"),
        ("Sushi Yama", "JAPONESA"),
        ("Sakura Sushi Bar", "JAPONESA"),
    ]

    for nome, categoria in dados:
        restaurante = Restaurante(nome, categoria)

        if categoria == "JAMAICANA":
            restaurante.adicionar_item_cardapio(Prato("Jerk Chicken", 38.90, "Frango temperado com especiarias jamaicanas"))
            restaurante.adicionar_item_cardapio(Prato("Ackee com Bacalhau", 42.00, "Prato tradicional da Jamaica"))
            restaurante.adicionar_item_cardapio(Bebida("Suco de Tamarindo", 8.00, "400ml"))
        elif categoria == "BRASILEIRA":
            restaurante.adicionar_item_cardapio(Prato("Feijoada Completa", 39.90, "Feijão preto com carnes e acompanhamentos"))
            restaurante.adicionar_item_cardapio(Prato("Coxinha", 12.00, "Salgado frito recheado com frango"))
            restaurante.adicionar_item_cardapio(Bebida("Suco de Caju", 7.50, "350ml"))
        elif categoria == "AFRICANA":
            restaurante.adicionar_item_cardapio(Prato("Muamba de Galinha", 41.00, "Frango cozido com quiabo e dendê"))
            restaurante.adicionar_item_cardapio(Prato("Fufu com Peixe", 37.50, "Massa de mandioca com peixe grelhado"))
            restaurante.adicionar_item_cardapio(Bebida("Suco de Bissap", 8.50, "400ml"))
        elif categoria == "JAPONESA":
            restaurante.adicionar_item_cardapio(Prato("Combinado Salmão", 45.90, "20 peças variadas de salmão"))
            restaurante.adicionar_item_cardapio(Prato("Hot Roll", 28.50, "8 unidades empanadas"))
            restaurante.adicionar_item_cardapio(Bebida("Chá Verde", 6.00, "300ml"))

        restaurante.adicionar_avaliacao(Avaliacao("Cliente Teste", 4.5))


def exibir_banner():
    banner = r"""
████████╗███████╗███╗░░██╗░██████╗░░█████╗░██╗░░░░░███████╗███╗░░██╗░██████╗░░█████╗░
╚══██╔══╝██╔════╝████╗░██║██╔════╝░██╔══██╗██║░░░░░██╔════╝████╗░██║██╔════╝░██╔══██╗
░░░██║░░░█████╗░░██╔██╗██║██║░░██╗░██║░░██║██║░░░░░█████╗░░██╔██╗██║██║░░██╗░██║░░██║
░░░██║░░░██╔══╝░░██║╚████║██║░░╚██╗██║░░██║██║░░░░░██╔══╝░░██║╚████║██║░░╚██╗██║░░██║
░░░██║░░░███████╗██║░╚███║╚██████╔╝╚█████╔╝███████╗███████╗██║░╚███║╚██████╔╝╚█████╔╝
░░░╚═╝░░░╚══════╝╚═╝░░╚══╝░╚═════╝░░╚════╝░╚══════╝╚══════╝╚═╝░░╚══╝░╚═════╝░░╚════╝░
"""
    print(banner)


def menu():
    exibir_banner()
    print("1. Cadastrar restaurante")
    print("2. Listar restaurantes")
    print("3. Alternar estado do restaurante")
    print("4. Adicionar avaliação")
    print("5. Adicionar item ao cardápio")
    print("6. Exibir cardápio")
    print("7. Sair")
    return input("\nEscolha uma opção: ")


def selecionar_restaurante():
    nome = input("Nome do restaurante: ")
    restaurante = Restaurante.buscar_por_nome(nome)
    if not restaurante:
        print("Restaurante não encontrado.")
    else:
        print(f"Restaurante selecionado: {restaurante.nome}")
    return restaurante


def cadastrar_restaurante():
    nome = input("Nome do restaurante: ")

    categorias = {
        "1": "JAMAICANA",
        "2": "BRASILEIRA",
        "3": "AFRICANA",
        "4": "JAPONESA",
    }

    print("\nCategorias disponíveis:")
    for chave, valor in categorias.items():
        print(f"{chave}. {valor}")

    while True:
        opcao_categoria = input("Escolha a categoria (número ou nome): ").strip().upper()

        if opcao_categoria in categorias:
            categoria = categorias[opcao_categoria]
            break
        elif opcao_categoria in categorias.values():
            categoria = opcao_categoria
            break

        print("Opção inválida. Tente novamente.")

    Restaurante(nome, categoria)
    print(f"Restaurante '{nome.title()}' cadastrado com sucesso!")


def alternar_estado():
    restaurante = selecionar_restaurante()
    if restaurante:
        restaurante.alternar_estado()
        status = "Aberto" if restaurante.ativo else "Fechado"
        print(f"Novo estado de '{restaurante.nome}': {status}")


def adicionar_avaliacao():
    restaurante = selecionar_restaurante()
    if restaurante:
        cliente = input("Nome do cliente: ")
        while True:
            try:
                nota = float(input("Nota (0 a 5): "))
                if 0 <= nota <= 5:
                    break
                print("A nota deve estar entre 0 e 5.")
            except ValueError:
                print("Digite um número válido.")
        avaliacao = Avaliacao(cliente, nota)
        restaurante.adicionar_avaliacao(avaliacao)
        print("Avaliação adicionada com sucesso!")


def adicionar_item_cardapio():
    restaurante = selecionar_restaurante()
    if not restaurante:
        return
    print("1. Prato")
    print("2. Bebida")
    tipo = input("Tipo de item: ")
    nome = input("Nome: ")
    preco = float(input("Preço: "))
    if tipo == "1":
        descricao = input("Descrição: ")
        item = Prato(nome, preco, descricao)
    elif tipo == "2":
        tamanho = input("Tamanho: ")
        item = Bebida(nome, preco, tamanho)
    else:
        print("Opção inválida.")
        return
    restaurante.adicionar_item_cardapio(item)
    print("Item adicionado ao cardápio!")


def exibir_cardapio():
    restaurante = selecionar_restaurante()
    if restaurante:
        restaurante.exibir_cardapio()


def main():
    seed_dados()
    while True:
        opcao = menu()
        if opcao == "1":
            cadastrar_restaurante()
        elif opcao == "2":
            Restaurante.listar_restaurantes()
        elif opcao == "3":
            alternar_estado()
        elif opcao == "4":
            adicionar_avaliacao()
        elif opcao == "5":
            adicionar_item_cardapio()
        elif opcao == "6":
            exibir_cardapio()
        elif opcao == "7":
            print("Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")
        input("\nPressione Enter para continuar...")


if __name__ == "__main__":
    main()