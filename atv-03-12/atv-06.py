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
    def processar_pagamento(self, valor):
        pass


class PagamentoPix(Pagamento):
    def processar_pagamento(self, valor):
        return "Pagamento realizado via PIX com sucesso!"


class PagamentoCartao(Pagamento):
    def processar_pagamento(self, valor):
        return "Pagamento realizado via cartão com sucesso!"


class PagamentoBoleto(Pagamento):
    def processar_pagamento(self, valor):
        return "Pagamento realizado via boleto com sucesso!"


print("\nEscolha a forma de pagamento:")
print("1 - PIX")
print("2 - Cartão")
print("3 - Boleto")

opcao = input("Digite sua opção: ")

# Verificar o valor
while True:
    valor = float(input("Digite o valor do pagamento: R$ "))

    if valor <= 0:
        print("Valor inválido! Digite um valor maior que zero.")
    else:
        break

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
    print("Valor: R$", valor)


