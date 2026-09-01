from dao.funcionario_dao import FuncionarioDao
from dao.categoria_dao import CategoriaDao
from dao.fornecedor_dao import FornecedorDao
from controllers.main_controller import PessoaController
from controllers.categoria_controller import CategoriaController
from controllers.fornecedor_controller import FornecedorController
from models.funcionario_model import Funcionario
from views.menu_view import LoginView
from views.categoria_view import CategoriaView
from views.fornecedor_view import FornecedorView


def main():
    dao = FuncionarioDao()
    if dao.buscar_por_id('1') is None:
        admin_teste = Funcionario(nome = 'ADMIN', cpf = '000', id = '1', senha = '123')
        dao.salvar(admin_teste)

    view = LoginView()
    categoria_view = CategoriaView()
    categoria_dao = CategoriaDao()
    fornecedor_dao = FornecedorDao()
    fornecedor_view = FornecedorView()
    categoria_controller = CategoriaController(categoria_dao, categoria_view)
    fornecedor_controller = FornecedorController(fornecedor_dao, fornecedor_view)

    controller = PessoaController(dao, view, categoria_controller, fornecedor_controller)

    controller.iniciar()

if __name__ == '__main__':
    main()
