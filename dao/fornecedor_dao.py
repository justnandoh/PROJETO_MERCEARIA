import json
from models.fornecedor_model import Fornecedor
class FornecedorDao:
    def __init__(self):
        self.nome_arquivo = 'fornecedores.json'

    def salvar(self, fornecedor):
        try:
            with open(self.nome_arquivo, 'r') as arquivo:
                lista_dados = json.load(arquivo)
        except FileNotFoundError:
            lista_dados = []

        fornecedor_dict = fornecedor.__dict__
        lista_dados.append(fornecedor_dict)

        with open(self.nome_arquivo, 'w') as arquivo:
            json.dump(lista_dados, arquivo, indent = 4)
        

    def listar_todos(self):
        lista_dados_nova = []
        try:
            with open(self.nome_arquivo, 'r') as arquivo:
                lista_dados = json.load(arquivo)
        except FileNotFoundError:
            lista_dados = []
        for dicionario in lista_dados:
            objeto = Fornecedor(id = dicionario['id'],
                                nome = dicionario['nome'],
                                cnpj = dicionario['cnpj'])
            lista_dados_nova.append(objeto)
        return lista_dados_nova

    def buscar_por_id(self, id_procurado):
        try:
            with open(self.nome_arquivo, 'r') as arquivo:
                lista_dados = json.load(arquivo)
        except FileNotFoundError:
            return None

        for dados_fornecedor in lista_dados:
            if dados_fornecedor['id'] == id_procurado:
                fornecedor_objeto = Fornecedor(
                    id = dados_fornecedor['id'],
                    nome = dados_fornecedor['nome'],
                    cnpj = dados_fornecedor['cnpj']
                )
                return fornecedor_objeto
        return None

    def alterar_fornecedor(self, id_procurado, fornecedor_atualizado):
        try:
            with open(self.nome_arquivo, 'r') as arquivo:
                lista_dados = json.load(arquivo)
        except FileNotFoundError:
            return False

        alterou = False
        for dados_fornecedor in lista_dados:
            if dados_fornecedor['id'] == id_procurado:
                dados_fornecedor['id'] = fornecedor_atualizado.id
                dados_fornecedor['nome'] = fornecedor_atualizado.nome.title()
                dados_fornecedor['cnpj'] = fornecedor_atualizado.cnpj
                alterou = True
                break

        if alterou:
            with open(self.nome_arquivo, 'w') as arquivo:
                json.dump(lista_dados, arquivo, indent = 4)
            return True
        return False

    def remover_fornecedor(self, id_procurado):
        try:
            with open(self.nome_arquivo, 'r') as arquivo:
                lista_dados = json.load(arquivo)
        except FileNotFoundError:
            return False
        nova_lista = []
        alterou = False

        for dados_fornecedor in lista_dados:
            if dados_fornecedor['id'] != id_procurado:
                nova_lista.append(dados_fornecedor)
            else:
                alterou = True
        if alterou:
            with open(self.nome_arquivo, 'w') as arquivo:
                json.dump(nova_lista, arquivo, indent=4)
            return True
        return False