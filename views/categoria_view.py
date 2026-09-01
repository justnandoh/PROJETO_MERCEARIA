class CategoriaView:
    def menu_categoria(self):
        print('\n--- Menu das Categorias ---')
        print('1. Cadastrar')
        print('2. Listar')
        print('3. Alterar')
        print('4. Remover')
        print('5. Voltar')
        opcao = input('Escolha uma opção: ')
        return opcao
    
    def mostrar_mensagem(self, mensagem):
        print(mensagem)

    def mostrar_erro(self, mensagem):
        print('Erro:',mensagem)

    def criar_categoria(self):
        while True:
            nome = input('\nDigite o nome para a categoria nova: ').lower()
            if not nome:
                self.mostrar_erro('Nome não pode ser vazio.\n')
                continue
            if not nome.replace(' ', '').isalpha():
                self.mostrar_erro('O nome deve conter apenas letras.\n')
                continue

            id = input('Digite o ID para a categoria nova: ').lower()
            if not id.replace(' ', '').isdigit():
                self.mostrar_erro('ID deve ser numérico.\n')
                continue
            
            return id, nome.title()

    def listar_todas_categorias(self, lista):
        if not lista:
            self.mostrar_erro('Nenhuma categoria cadastrada.')
            return

        print('\n-->> Lista de Categorias <<--')
        for categoria in lista:
            self.mostrar_mensagem('--------------------------------')
            self.mostrar_mensagem(f'CATEGORIA: {categoria.nome} | ID: {categoria.id}')
        self.mostrar_mensagem('--------------------------------')

    def pedir_categoria(self):
        id_informado = input('Digite o ID da categoria: ')
        return id_informado
    
    def pedir_id(self):
        id = input('Digite o novo ID: ')
        return id

