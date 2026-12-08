# Sistema de Notificações:
# Crie uma classe abstrata Notificacao.

# Requisitos:
# Crie um método abstrato enviar().
# Crie uma classe NotificacaoEmail.
# Crie uma classe NotificacaoSMS.
# Crie uma classe NotificacaoPush.
# Cada classe deverá implementar sua própria forma de envio, façam um mock
# isso com uma mensagem diferente no return.

from abc import ABC, abstractmethod

class Notificacao(ABC):
    @abstractmethod
    def enviar(self):
        pass

class NotificacaoEmail(Notificacao):
    def enviar(self):
        return "Notificação enviada por email."

class NotificacaoSMS(Notificacao):
    def enviar(self):
        return "Notificação enviada por SMS."

class NotificacaoPush(Notificacao):
    def enviar(self):
        return "Notificação enviada por push."

# Criando os objetos
email = NotificacaoEmail()
sms = NotificacaoSMS()
push = NotificacaoPush()

# Enviando as notificações
print(email.enviar())
print(sms.enviar())
print(push.enviar())
