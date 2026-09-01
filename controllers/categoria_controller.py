
from models.categoria_model import Categoria
from views.menu_view import LoginView
from views.categoria_view import CategoriaView
class CategoriaController:
    def __init__(self, dao, view):
        self.dao = dao
        self.view = view

    def iniciar(self):
        while True:
            opcao = self.view.menu_categoria()
            if opcao == '1':
                self.cadastrar_categoria()
            elif opcao == '2':
                self.listar_categorias()
            elif opcao == '3':
                self.alterar_categoria()
            elif opcao == '4':
                self.remover_categoria()
            elif opcao == '5':
                break

    def _banco_esta_vazio(self):
        todas = self.dao.listar_todas()
        if not todas:
            self.view.mostrar_erro('Nenhuma categoria cadastrada ainda.\n')
            return True
        return False 
   
    def cadastrar_categoria(self):
        while True:
            id_digitado, nome_digitado = self.view.criar_categoria()
        
            if self.dao.buscar_por_id(id_digitado) is not None:
                self.view.mostrar_erro('ID indisponível (já utilizado).')
                return
            if self.dao.buscar_por_nome(nome_digitado) is not None:
                self.view.mostrar_erro('Nome indisponível (já utilizado).')
                return
            nova_categoria = Categoria(nome = nome_digitado, id = id_digitado)
            self.dao.salvar(nova_categoria)
            self.view.mostrar_mensagem('Categoria adicionada.')
            return
    
    def listar_categorias(self):
        if self._banco_esta_vazio():
            return
        lista_categorias = self.dao.listar_todas()
        self.view.listar_todas_categorias(lista_categorias)


    def alterar_categoria(self):
        if self._banco_esta_vazio():
            return
        id_para_alterar = self.view.pedir_categoria()
        categoria_existente = self.dao.buscar_por_id(id_para_alterar)
        if categoria_existente is None:
            self.view.mostrar_erro('Categoria não existe.')
            return
        novo_id = self.view.pedir_id()
        if novo_id != id_para_alterar:
            if self.dao.buscar_por_id(novo_id) is not None:
                self.view.mostrar_erro('Este novo ID já está sendo utilizado por outra categoria.')
                return
        sucesso = self.dao.alterar_categoria(id_para_alterar, novo_id)
        if sucesso:
            self.view.mostrar_mensagem('Categoria alterada com sucesso.')
    
    def remover_categoria(self):
        if self._banco_esta_vazio():
            return
        categoria_para_remover = self.view.pedir_categoria()
        categoria_existente = self.dao.buscar_por_id(categoria_para_remover)
        if categoria_existente is None:
            self.view.mostrar_erro('Categoria não existe.')
            return
        sucesso = self.dao.remover_categoria(categoria_para_remover)
        if sucesso:
            self.view.mostrar_mensagem('Categoria removida com sucesso.')
            return
        self.view.mostrar_erro('Não foi possível remover a categoria.')