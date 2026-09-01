#LÓGICA
import sys
from models.funcionario_model import Pessoa
from views.menu_view import LoginView
from views.categoria_view import CategoriaView

class PessoaController:
    def __init__(self, dao, view, categoria_controller, fornecedor_controller):
        self.dao = dao
        self.view = view
        self.categoria_controller = categoria_controller
        self.fornecedor_controller = fornecedor_controller
    
    def iniciar(self):
        while True:
            id_digitado, senha_digitada = self.view.mostrar_tela_login()
            if id_digitado is None:
                self.view.mostrar_mensagem('Encerrando sistema. Até logo!')
                sys.exit()
            funcionario = self.dao.buscar_por_id(id_digitado)
            if funcionario is None:
                self.view.mostrar_erro('Usuário não cadastrado.\n')
            else:
                if funcionario.senha == senha_digitada:
                    self.view.mostrar_mensagem(f'Login efetuado em {funcionario.nome}!')
                    self.menu_principal()
                else:
                    self.view.mostrar_erro('Senha incorreta.\n')
                    

    def menu_principal(self):
        while True:
            opcao = self.view.mostrar_menu_principal()
            if opcao == '1':
                self.categoria_controller.iniciar()
            elif opcao == '2':
                self.fornecedor_controller.iniciar()
            elif opcao == '3':
                pass
            elif opcao == '4':
                pass
            elif opcao == '5':
                pass
            elif opcao == '6':
                pass
            elif opcao == '7':
                pass
            elif opcao == '0':
                self.view.mostrar_mensagem('Logout realizado.')
                break
            else:
                self.view.mostrar_mensagem('Opção inválida')