from views.fornecedor_view import FornecedorView
from models.fornecedor_model import Fornecedor
from dao.fornecedor_dao import FornecedorDao

class FornecedorController:
    def __init__(self, dao, view):
        self.dao = dao
        self.view = view

    def iniciar(self):
        while True:
            opcao = self.view.menu_fornecedor()
            if opcao == '1':
                self.cadastrar_fornecedor()
            if opcao == '2':
                self.listar_fornecedores()
            if opcao == '3':
                self.alterar_fornecedor()
            if opcao == '4':
                self.remover_fornecedor()
            if opcao == '5':
                break

    def _banco_esta_vazio(self):
        todos = self.dao.listar_todos()
        if not todos:
            self.view.mostrar_erro('Nenhum fornecedor cadastrado ainda.\n')
            return True
        return False
    
    def cadastrar_fornecedor(self):
        while True:
            id_digitado, nome_digitado, cnpj_digitado = self.view.criar_fornecedor()

            if self.dao.buscar_por_id(id_digitado) is not None:
                self.view.mostrar_erro('ID indisponível (já utilizado).\n')
                return
            novo_fornecedor = Fornecedor(id = id_digitado, nome = nome_digitado, cnpj = cnpj_digitado)
            self.dao.salvar(novo_fornecedor)
            self.view.mostrar_mensagem('Fornecedor cadastrado com sucesso!')
            return
        
    def listar_fornecedores(self):
        if self._banco_esta_vazio():
            return
        lista = self.dao.listar_todos()
        self.view.listar_todos_fornecedores(lista)

    def alterar_fornecedor(self):
        if self._banco_esta_vazio():
            return
        id_para_alterar = self.view.pedir_fornecedor()
        fornecedor_existente = self.dao.buscar_por_id(id_para_alterar)
        if fornecedor_existente is None:
            self.view.mostrar_erro('Fornecedor não existe.')
            return
        novo_id, novo_nome, novo_cnpj = self.view.pedir_novos_dados_fornecedor()

        if novo_id != id_para_alterar:
            if self.dao.buscar_por_id(novo_id) is not None:
                self.view.mostrar_erro('Este novo ID já está sendo utilizado por outro fornecedor.')
                return
        fornecedor_atualizado = Fornecedor(id=novo_id, nome=novo_nome, cnpj=novo_cnpj)
        sucesso = self.dao.alterar_fornecedor(id_para_alterar, fornecedor_atualizado)
        if sucesso:
            self.view.mostrar_mensagem('Fornecedor alterado com sucesso!')
            
    def remover_fornecedor(self):
        if self._banco_esta_vazio():
            return
        id_para_remover = self.view.pedir_fornecedor()
        fornecedor_existente = self.dao.buscar_por_id(id_para_remover)
        if fornecedor_existente is None:
            self.view.mostrar_erro('Fornecedor não existe')
            return
        sucesso = self.dao.remover_fornecedor(id_para_remover)
        if sucesso:
            self.view.mostrar_mensagem('Fornecedor removido com sucesso.')
            return
        self.view.mostrar_erro('Não foi possível remover o fornecedor.')
        
            