class ListaCompras:
    def __init__(self):
        self.produtos = {}
        self.contador_id = 1
        self.unidades = {
            1: "Quilograma",
            2: "Grama",
            3: "Litro",
            4: "Mililitro",
            5: "Unidade",
            6: "Metro",
            7: "Centímetro"
        }

    def exibir_cabecalho(self):
        print("=" * 50)
        print("        LISTA DE COMPRAS SIMPLES")
        print("=" * 50)
        print()

    def exibir_menu(self):
        print("\nMenu de Opções:")
        print("1. Adicionar produto")
        print("2. Remover produto")
        print("3. Pesquisar produtos")
        print("4. Sair do programa")
        print("-" * 30)

    def listar_produtos(self):
        if not self.produtos:
            print("Sua lista de compras está vazia.")
            return
        
        print("\nSUA LISTA DE COMPRAS:")
        print("-" * 60)
        print(f"{'ID':<4} {'Nome':<15} {'Quantidade':<12} {'Unidade':<12} {'Descrição'}")
        print("-" * 60)
        
        for id_produto, produto in self.produtos.items():
            print(f"{id_produto:<4} {produto['nome']:<15} {produto['quantidade']:<12} {produto['unidade']:<12} {produto['descricao']}")
        
        print("-" * 60)

    def adicionar_produto(self):
        print("\nADICIONAR NOVO PRODUTO")
        print("-" * 30)
        
        # Solicitar nome do produto
        nome = input("Nome do produto: ").strip()
        if not nome:
            print("Erro: O nome do produto não pode estar vazio.")
            return
        
        # Solicitar unidade de medida
        print("\nUnidades de medida disponíveis:")
        for key, value in self.unidades.items():
            print(f"{key}. {value}")
        
        try:
            opcao_unidade = int(input("\nSelecione a unidade de medida (1-7): "))
            if opcao_unidade not in self.unidades:
                print("Erro: Opção de unidade inválida.")
                return
            unidade = self.unidades[opcao_unidade]
        except ValueError:
            print("Erro: Por favor, digite um número válido.")
            return
        
        # Solicitar quantidade
        try:
            quantidade = float(input("Quantidade: "))
            if quantidade <= 0:
                print("Erro: A quantidade deve ser maior que zero.")
                return
        except ValueError:
            print("Erro: Por favor, digite um número válido para a quantidade.")
            return
        
        # Solicitar descrição
        descricao = input("Descrição (opcional): ").strip()
        if not descricao:
            descricao = "Sem descrição"
        
        # Adicionar produto à lista
        id_produto = self.contador_id
        self.produtos[id_produto] = {
            'nome': nome,
            'unidade': unidade,
            'quantidade': quantidade,
            'descricao': descricao
        }
        self.contador_id += 1
        
        print(f"\nProduto '{nome}' adicionado com sucesso! ID: {id_produto}")

    def remover_produto(self):
        if not self.produtos:
            print("A lista de compras está vazia. Não há produtos para remover.")
            return
        
        print("\nREMOVER PRODUTO")
        print("-" * 30)
        
        try:
            id_produto = int(input("Digite o ID do produto que deseja remover: "))
            if id_produto in self.produtos:
                nome_produto = self.produtos[id_produto]['nome']
                del self.produtos[id_produto]
                print(f"Produto '{nome_produto}' (ID: {id_produto}) removido com sucesso!")
            else:
                print("Erro: ID não encontrado na lista de compras.")
        except ValueError:
            print("Erro: Por favor, digite um ID válido (número inteiro).")

    def pesquisar_produtos(self):
        if not self.produtos:
            print("A lista de compras está vazia. Não há produtos para pesquisar.")
            return
        
        print("\nPESQUISAR PRODUTOS")
        print("-" * 30)
        
        termo = input("Digite o nome ou parte do nome do produto: ").strip().lower()
        if not termo:
            print("Erro: Termo de pesquisa não pode estar vazio.")
            return
        
        resultados = []
        for id_produto, produto in self.produtos.items():
            if termo in produto['nome'].lower():
                resultados.append((id_produto, produto))
        
        if not resultados:
            print(f"Nenhum produto encontrado com o termo '{termo}'.")
            return
        
        print(f"\nForam encontrados {len(resultados)} produto(s) com o termo '{termo}':")
        print("-" * 60)
        print(f"{'ID':<4} {'Nome':<15} {'Quantidade':<12} {'Unidade':<12} {'Descrição'}")
        print("-" * 60)
        
        for id_produto, produto in resultados:
            print(f"{id_produto:<4} {produto['nome']:<15} {produto['quantidade']:<12} {produto['unidade']:<12} {produto['descricao']}")
        
        print("-" * 60)

    def executar(self):
        self.exibir_cabecalho()
        
        while True:
            self.listar_produtos()
            self.exibir_menu()
            
            try:
                opcao = int(input("Digite a opção desejada (1-4): "))
            except ValueError:
                print("Erro: Por favor, digite um número válido.")
                continue
            
            if opcao == 1:
                self.adicionar_produto()
            elif opcao == 2:
                self.remover_produto()
            elif opcao == 3:
                self.pesquisar_produtos()
            elif opcao == 4:
                print("\nObrigado por usar a Lista de Compras Simples!")
                print("Programa encerrado.")
                break
            else:
                print("Erro: Opção inválida. Por favor, escolha uma opção entre 1 e 4.")

# Executar o programa
if __name__ == "__main__":
    app = ListaCompras()
    app.executar()