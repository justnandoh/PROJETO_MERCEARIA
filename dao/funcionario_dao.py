#ACESSA OS DADOS PERSISTENTES
import json
from models.funcionario_model import Funcionario
class FuncionarioDao:
    def __init__(self):
            self.nome_arquivo = 'funcionarios.json'

    def salvar(self, funcionario):
        try:
            with open(self.nome_arquivo, 'r') as arquivo:
                lista_dados = json.load(arquivo)
        except FileNotFoundError:
            lista_dados = []

        funcionario_dict = funcionario.__dict__
        lista_dados.append(funcionario_dict)

        with open(self.nome_arquivo, 'w') as arquivo:
            json.dump(lista_dados, arquivo, indent = 4)

    def buscar_por_id(self, id_procurado):
        try:
            with open(self.nome_arquivo, 'r') as arquivo:
                lista_dados = json.load(arquivo)
        except FileNotFoundError:
            return None
        
        for dados_func in lista_dados:
            if dados_func['id'] == id_procurado:
                funcionario_objeto = Funcionario(
                    id = dados_func['id'],
                    nome = dados_func['nome'],
                    cpf = dados_func['cpf'],
                    senha = dados_func['senha'],
                )
                return funcionario_objeto
        return None