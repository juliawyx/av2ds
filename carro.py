import random
class Carro:
    def __init__(self, marca, modelo, placa, valor_diaria):
        self.marca = marca
        self.modelo = modelo
        self.placa = placa
        self.valor_diaria = valor_diaria
        self.quilometragem = 0
        self.disponivel = True

    def exibir(self):
        status = "Disponível" if self.disponivel else "Alugado"
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Placa: {self.placa}")
        print(f"Valor da diária: R$ {self.valor_diaria}")
        print(f"Quilometragem: {self.quilometragem} km")
        print(f"Disponibilidade: {status}")

    def alugar(self):
        if self.disponivel:
            self.disponivel = False
            print(f"Carro {self.placa} alugado!")
        else:
            print(f"Carro {self.placa} não está disponível para ser alugado.")

    def devolver(self, nova_quilometragem):
        if not self.disponivel:
            if nova_quilometragem > self.quilometragem:
                self.quilometragem = nova_quilometragem
                self.disponivel = True
                print(f"Carro {self.placa} devolvido! Quilometragem atualizada para {self.quilometragem} km.")
            else:
                print(f"Quilometragem inválida! Deve ser maior que ({self.quilometragem} km).")
        else:
            print(f"Carro {self.placa} não está alugado para ser devolvido.")