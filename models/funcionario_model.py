    #MODELAGEM DE DADOS

class Pessoa:
    def __init__(self, nome, cpf, id):
        self.nome = nome
        self.cpf = cpf
        self.id = id

class Funcionario(Pessoa):
    def __init__(self, nome, cpf, id, senha):
        super().__init__(nome, cpf, id)
        self.senha = senha

class Cliente(Pessoa):
    def __init__(self, nome, cpf, id):
        super().__init__(nome, cpf, id) 