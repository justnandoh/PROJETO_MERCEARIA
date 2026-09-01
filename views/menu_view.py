#INTERFACE GRÁFICA
class LoginView:
    def mostrar_mensagem(self, texto_mensagem):
        print(texto_mensagem)
        
    def mostrar_erro(self, mensagem):
        print('Erro:',mensagem)


    def mostrar_tela_login(self):
        print('\n---MERCEARIA JUSTNANDOH---')
        print('Faça login para iniciar.\n')
        id_digitado = input('ID: ')
        if id_digitado == '0':
            return None, None
        senha_digitada = input('SENHA: ')
        if senha_digitada == '0':
            return None, None
        return id_digitado, senha_digitada
    
    def mostrar_menu_principal(self):
        print('\n--- MENU PRINCIPAL MERCEARIA ---')
        print('1. Gerenciar Categorias')
        print('2. Gerenciar Fornecedores')
        print('3. Gerenciar Produtos')
        print('4. Gerenciar Clientes')
        print('5. Gerenciar Funcionários')
        print('6. Frente de Caixa (Vendas)')
        print('7. Relatórios')
        print('0. Sair/Logout')

        opcao = input('Escolha uma opção: ')
        return opcao