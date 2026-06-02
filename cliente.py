class Cliente:
    def __init__ (self, nome, CPF, telefone, email):
        self.nome = None
        self.__cpf = None
        self._telefone = None
        self._email = None

    def validar_nome(self, nome):
        if nome is not None and len(nome) > 0:
            return self.nome
        
    
    def validar_CPF(self, cpf):
        if cpf == 11:
            return self.__cpf
            
    def validar_telefone(self, telefone):
        if len(telefone) == 10 or len(telefone) == 11:
            return self._telefone