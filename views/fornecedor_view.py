class FornecedorView:
    def menu_fornecedor(self):
        print('\n--- Menu De Fornecedores ---')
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

    def criar_fornecedor(self):
        while True:
            nome = input('\nDigite o nome do fornecedor novo: ').lower()
            if not nome:
                self.mostrar_erro('Nome não pode ser vazio.\n')
                continue
            if not nome.replace(' ', '').isalpha():
                self.mostrar_erro('O nome deve conter apenas letras.\n')
                continue

            id = input('Digite o ID para o fornecedor novo: ').lower()
            if not id.replace(' ', '').isdigit():
                self.mostrar_erro('ID deve ser numérico.\n')
                continue

            cnpj = input('Digte o CNPJ para o fornecedor novo: ').lower()
            if not cnpj:
                self.mostrar_erro('CNPJ não pode ser vazio.\n')
                continue
            if not len(cnpj) == 14 or not cnpj.isdigit():
                self.mostrar_erro('O CNPJ precisa ser composto por 14 números.')
                continue
            
            return id, nome.title(), cnpj
        
    def listar_todos_fornecedores(self, lista):
        if not lista:
            self.mostrar_erro('Nenhum fornecedor cadastrado')
            return

        print('\n-->> Lista de Fornecedores <<--')
        for fornecedor in lista:
            self.mostrar_mensagem('--------------------------------')
            self.mostrar_mensagem(f'FORNECEDOR: {fornecedor.nome}')
            self.mostrar_mensagem(f'ID: {fornecedor.id} | CNPJ: {fornecedor.cnpj}')
        self.mostrar_mensagem('--------------------------------')

    def pedir_fornecedor(self):
        id = input('Digite o ID do fornecedor: ')
        return id

    def pedir_id(self):
        novo_id = input('Digite o novo ID: ')
        return novo_id

    def pedir_novos_dados_fornecedor(self):
        while True:
            print('\n--- DIGITE OS NOVOS DADOS ---')
            novo_id = input('Novo ID: ')
            if not novo_id.replace(' ', '').isdigit():
                self.mostrar_erro('ID deve ser numérico.')
                continue

            novo_nome = input('Novo nome: ').lower()
            if not novo_nome:
                self.mostrar_erro('Nome não pode ser vazio.')
                continue
            if not novo_nome.replace(' ', '').isalpha():
                self.mostrar_erro('O nome deve conter apenas letras.')
                continue

            novo_cnpj = input('Novo CNPJ: ')
            if not novo_cnpj:
                self.mostrar_erro('CNPJ não pode ser vazio.\n')
                continue
            if not len(novo_cnpj) == 14 or not novo_cnpj.isdigit():
                self.mostrar_erro('O CNPJ precisa ser composto por 14 números.')
                continue

            return novo_id, novo_nome, novo_cnpj