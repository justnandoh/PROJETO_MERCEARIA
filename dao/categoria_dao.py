import json
from models.categoria_model import Categoria

class CategoriaDao:
    def __init__(self):
        self.nome_arquivo = 'categorias.json'

    def salvar(self, categoria):
        try:
            with open('categorias.json', 'r') as arquivo:
                lista_dados = json.load(arquivo)
        except FileNotFoundError:
            lista_dados = []

        categoria_dict = categoria.__dict__
        lista_dados.append(categoria_dict)

        with open(self.nome_arquivo, 'w') as arquivo:
            json.dump(lista_dados, arquivo, indent = 4)

    def listar_todas(self):
        lista_dados_nova = []
        try:
            with open('categorias.json', 'r') as arquivo:
                lista_dados= json.load(arquivo)
        except FileNotFoundError:
            lista_dados = []
        for dicionario in lista_dados:
            objeto = Categoria(id = dicionario['id'], nome = dicionario['nome'])
            lista_dados_nova.append(objeto)
        return lista_dados_nova

    def buscar_por_id(self, id_procurado):
        try:
            with open(self.nome_arquivo, 'r') as arquivo:
                lista_dados = json.load(arquivo)
        except FileNotFoundError:
            return None
        
        for dados_categoria in lista_dados:
            if dados_categoria['id'] == id_procurado:
                categoria_objeto = Categoria(
                    id = dados_categoria['id'],
                    nome = dados_categoria['nome']

                )
                return categoria_objeto
        return None
    
    def buscar_por_nome(self, nome_procurado):
        try:
            with open(self.nome_arquivo, 'r') as arquivo:
                lista_dados = json.load(arquivo)
        except FileNotFoundError:
            return None
        
        for dados_categoria in lista_dados:
            if dados_categoria['nome'].lower() == nome_procurado.lower():
                categoria_objeto = Categoria(
                    id = dados_categoria['id'],
                    nome = dados_categoria['nome']
                )
                return categoria_objeto
        return None
            
    def alterar_categoria(self, id_procurado, novo_id):
        try:
            with open(self.nome_arquivo, 'r') as arquivo:
                lista_dados = json.load(arquivo)
        except FileNotFoundError:
            return False

        alterou = False
        for dados_categoria in lista_dados:
            if dados_categoria['id'] == id_procurado:
                dados_categoria['id'] = novo_id
                alterou = True
                break

        if alterou:
            with open(self.nome_arquivo, 'w') as arquivo:
                json.dump(lista_dados, arquivo, indent=4)
            return True
        return False
    
    def remover_categoria(self, id_procurado):
        try:
            with open(self.nome_arquivo, 'r') as arquivo:
                lista_dados = json.load(arquivo)
        except FileNotFoundError:
            return False
        nova_lista = []
        alterou = False

        for dados_categoria in lista_dados: 
            if dados_categoria['id'] != id_procurado:
                nova_lista.append(dados_categoria)
            else:
                alterou = True
        if alterou:
            with open(self.nome_arquivo, 'w') as arquivo:
                json.dump(nova_lista, arquivo, indent=4)
            return True
        return False