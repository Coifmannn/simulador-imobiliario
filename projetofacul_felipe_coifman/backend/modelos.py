from abc import ABC, abstractmethod

class Imovel(ABC):
    def __init__(self, tipo: str, valor_base: float):
        self.tipo = tipo
        self.valor_base = valor_base
        self.taxa_contrato_total = 2000.00

    @abstractmethod
    def calcular_aluguel_mensal(self) -> float:
        pass

class Apartamento(Imovel):
    def __init__(self, qtd_quartos: int, possui_garagem: bool, possui_criancas: bool):
        super().__init__(tipo="Apartamento", valor_base=700.00)
        self.qtd_quartos = qtd_quartos
        self.possui_garagem = possui_garagem
        self.possui_criancas = possui_criancas

    def calcular_aluguel_mensal(self) -> float:
        total = self.valor_base
        if self.qtd_quartos == 2:
            total += 200.00
        if self.possui_garagem:
            total += 300.00
        if not self.possui_criancas:
            total *= 0.95
        return total

class Casa(Imovel):
    def __init__(self, qtd_quartos: int, possui_garagem: bool):
        super().__init__(tipo="Casa", valor_base=900.00)
        self.qtd_quartos = qtd_quartos
        self.possui_garagem = possui_garagem

    def calcular_aluguel_mensal(self) -> float:
        total = self.valor_base
        if self.qtd_quartos == 2:
            total += 250.00
        if self.possui_garagem:
            total += 300.00
        return total

class Estudio(Imovel):
    def __init__(self, qtd_vagas: int):
        super().__init__(tipo="Estúdio", valor_base=1200.00)
        self.qtd_vagas = qtd_vagas

    def calcular_aluguel_mensal(self) -> float:
        total = self.valor_base
        if self.qtd_vagas > 0:
            total += 250.00
            if self.qtd_vagas > 2:
                vagas_extras = self.qtd_vagas - 2
                total += vagas_extras * 60.00
        return total