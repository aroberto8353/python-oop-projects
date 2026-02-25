# -*- coding: utf-8 -*-
"""
Created on Mon Feb 23 13:07:30 2026

@author: aroberto
"""

class Pessoa:
    
    """ Esta classe representa uma pessoa. """
    
    # Atributos de classe
    contador_pessoa = 0
    
    
    # Contrutor da classe pessoa
    def __init__(self, nome, idade=0):
        
        if Pessoa.validar_idade(idade) and Pessoa.validar_nome(nome):
            self.idade = idade
            Pessoa.contador_pessoa += 1
            self.id_pessoa = Pessoa.contador_pessoa
            self.nome = nome
        else:
            print("Alguma coisa correu mal.")
     
        
    ### MÉTODOS DE INSTÂNCIA ###
    
    def apresentar_se(self):
        """ metodo para apresentação de uma pessoa. """
        return f'Olá eu sou o {self.nome}, estou com {self.idade} anos de idade e tenho o número {self.id_pessoa} como identificador.\n'
    
    def alterar_idade(self, idade):
        """ Altera a idade de uma determinada pessoa. """
        if Pessoa.validar_idade(idade):
            self.idade = idade
        else:
            print("Alguma coisa correu mal.")
    
    
    # MÉTODOS PRIVADOS
    
    # Método para validação de idade
    @staticmethod
    def validar_idade(idade):
        
        if isinstance(idade, int) and idade >= 0:
            return True
        else: 
            return False

    # Método para validação de nome
    @staticmethod
    def validar_nome(nome):
        
        if nome not in ["", " "]:
            return True
        else: 
            return False        
    
    
    
    #### Métodos especiais ### 
    
    # Método para comparar idade das pessoas
    def __gt__(self, outro):
        return self.idade > outro.idade
    
    # Método que imprime as informações da pessoa.
    def __str__(self):
        return f"Cidadão número: {self.id_pessoa}\nNome: {self.nome}\nIdade: {self.idade}\n"


# Criação da classe Funcionario que herdará da classe pessoa

class Funcionario(Pessoa):
    
    # variavel de classe
    cont_funcionario = 0
    
    # construtor da classe
    def __init__(self, nome, idade, funcao, salario, data_admissao):
        # chama o construtor da classe pai neste caso a classe pessoa
        super().__init__(nome, idade)
        
        # Incrementa a variavel de classe quando uma instância de Funcionario é criada e 
        # atribui este valor ao id_funcionário
        Funcionario.cont_funcionario += 1
        self.id_funcionario = Funcionario.cont_funcionario
        
        # Inicializa as variaveis de instancia
        self.funcao = funcao
        self.salario = salario
        self.data_admissao = data_admissao
        
    # Métodos de instãncia

    def receber_promocao(self, funcao):
        """ altera a funcao do funcionário """
        self.funcao = funcao
        
    
    def receber_aumento(self, valor):
        
        if self.validar_salario(valor):
            self.salario += valor
        else:
            print('O valor a aumentar não é válido')
    
    # Métodos privados
    
    @staticmethod
    def validar_salario(valor):
        if isinstance(valor, (int, float)) and valor > 0:
            return True
        else:
            return False
            
        
        
    #### Métodos especiais #####
        
    def __str__(self):
        return f"{super().__str__()}Funcionário número: {self.id_funcionario}\nFunção: {self.funcao}\nSalário: {self.salario}\nAdmitido aos: {self.data_admissao}\n"
    


# Classe Cliente herdará da classe Pessoa

class Cliente(Pessoa):
    
    # variaveis de classe
    total_clientes = 0
    
    # construtor
    def __init__(self, nome, idade, data_cadastro, tipo="particular", estado="Pendente"):
        
        if self.validar_tipo(tipo) and self.validar_estado(estado):
            
            try:
                
                #chamada do construtor da classe pai
                super().__init__(nome, idade);
                
                # inicialização da variavel da classe
                Cliente.total_clientes += 1
                
                # Inicialização das variaveis de instância
                self.id_cliente = Cliente.total_clientes
                self.tipo = tipo
                self.estado = estado
                self.data_cadastro = data_cadastro
                
            except Exception:
                print('Falha durante a criação do cliente')
            
        else:
            print('Alguma coisa correu mal durante a criação do cliente.\nVerifica os dados')
        
        
    # Métodos de instância
    
    # Métodos privados
    @staticmethod
    def validar_estado(estado):
        """ valida os estados permitidos para um cliente """
        if estado in ['Pendente', 'Activo', 'Inactivo', 'Bloqueado', 'Desactualizado']:
            return True
        else:
            return False
        
    @staticmethod
    def validar_tipo(tipo):
        """ valida os tipos de cliente que são permitidos """
        if tipo in ['Particular', 'Empresa', 'Grupo']:
            return True
        else:
            return False
    
    # Métodos especiais
    
    def __str__(self):
        return f"{super().__str__()}Cliente número: {self.id_cliente}\nCategoria: {self.tipo}\nEstado actual: {self.estado}\nData de cadastro: {self.data_cadastro}"
















adilson = Pessoa("Adilson Roberto", 33)
luisa = Pessoa("Luísa de Jesus", 24)

davilson = Funcionario("Davilson de Jesus Roberto", 33, "Ciêntista de Dados", 2500000, "25-06-2026")

cliente = Cliente("Makambo Tedy David", 49, "24-02-2026", "Particular", "Pendete")

#p.contador_pessoa = 4

print(adilson.apresentar_se())
print(luisa)
print(Pessoa.contador_pessoa)

adilson.alterar_idade(-21)

print(adilson.apresentar_se())

if adilson > luisa:
    print(f'O {adilson.nome} é mais velho em relação a {luisa.nome}\n')
else:
    print(f'O(A) {adilson.nome} é menor que o(a) {luisa.nome}\n')
    
print(davilson)

davilson.receber_aumento(100000)
davilson.receber_promocao('Expecialista de IA')

print(davilson)

print(cliente)