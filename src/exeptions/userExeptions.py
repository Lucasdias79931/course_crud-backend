class CPFAlreadyExists(Exception):
    def __init__(self, cpf):
        self.cpf = cpf
        self.message = f"CPF {cpf} is already registered."
        super().__init__(self.message)
