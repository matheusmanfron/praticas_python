produtos = {
    "camisa de futebol": 150.00,
    "bola de basquete": 90.00,
    "halter de 5 kg": 50.20
}
lista_produtos = [produtos]

def criar_produto(nome_produto, preco_produto):
    if nome_produto in produtos:
        print("Produto com este nome já registrado")
    else:
        produtos[nome_produto] = preco_produto
    return produtos

def deletar_produto(nome_produto):
    if nome_produto in produtos:
        del produtos[nome_produto]
    else:
        print("Não há produtos com esse nome: ")
    return produtos

def ordenar_precos(tipo):
    if tipo == "maior":
        itensOrdenados_maior = sorted(produtos.items(), key=lambda item: item[1], reverse = True)
        listaOrdenada_maior = dict(itensOrdenados_maior)
        return listaOrdenada_maior
    elif tipo == "menor":
        itensOrdenados_menor = sorted(produtos.items(), key=lambda item: item[1], reverse = False)
        listaOrdenada_menor = dict(itensOrdenados_menor)
        return listaOrdenada_menor
    else:
        return "Tipo inválido"
    
def visualizar_lista():
    return lista_produtos
    
while True:
    print("GERENCIADOR DE LISTA")
    print("1 - Visualizar lista")
    print("2 - Criar novo produto da lista")
    print("3 - Deletar produtos")
    print("4 - Ordenar por preços")
    print("5 - Sair do sistema")
    opc = int(input("Digite a opção que deseja utilizar: "))

    if opc == 1:
        observar_lista = visualizar_lista()
        print(observar_lista)
    elif opc == 2:
        nome_produto = str(input("Informe o nome do produto: ")).lower()
        preco_produto = float(input("Digite o preço do produto: "))
        produto = criar_produto(nome_produto, preco_produto)
        print(produto)
    elif opc == 3:
        nome_produto = str(input("Digite o nome do produto que deseja deletar: ")).lower()
        deletado_produto = deletar_produto(nome_produto)
        print(deletado_produto)
    elif opc == 4:
        tipo = str(input("Digite que tipo de ordem deseja(maior/menor): ")).lower()
        lista_precos = ordenar_precos(tipo)
        print(lista_precos)
    elif opc == 5:
        print("Encerrando o programa")
        break
    else:
        print("Opção inválida digite novamente: ")
