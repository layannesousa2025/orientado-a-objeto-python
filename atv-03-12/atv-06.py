# Sistema de pagamento
# Crie uma classe chamada Pagamento com um método processar_pagamento().

# Crie três classes filhas:
# PagamentoPix
# PagamentoCartao
# PagamentoBoleto

# Cada classe deve implementar o método processar_pagamento() com uma
# mensagem diferente.


print("------------------------------")
print("BEM-VINDO AO SISTEMA DE PAGAMENTO!")
print("------------------------------")

class Pagamento:
    def processar_pagamento(self):
        pass


class PagamentoPix(Pagamento):
    def processar_pagamento(self, valor):
        return "Pagamento realizado via PIX!"


class PagamentoCartao(Pagamento):
    def processar_pagamento(self, valor):
        return "Pagamento realizado via cartão!"


class PagamentoBoleto(Pagamento):
    def processar_pagamento(self, valor):
        return "Pagamento realizado via boleto!"


print("\nEscolha a forma de pagamento:")
print("1 - PIX")
print("2 - Cartão")
print("3 - Boleto")

opcao = input("Digite sua opção: ")
valor = float(input("Digite o valor do pagamento: R$ "))

if opcao == "1":
    pagamento = PagamentoPix()

elif opcao == "2":
    pagamento = PagamentoCartao()

elif opcao == "3":
    pagamento = PagamentoBoleto()

else:
    pagamento = None
    print("Opção inválida!")

if pagamento:
    print(pagamento.processar_pagamento(valor))
    print("Valor:", valor)

