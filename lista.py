from nodo import Nodo


class Lista:
    def __init__(self):
        self.head = None

    def add_valor(self, valor):
        novo_no = Nodo(valor)

        if not self.head:
            self.head = novo_no
            return

        atual = self.head

        while atual.proximo:
            atual = atual.proximo

        atual.proximo = novo_no

    def imprime_lista(self):
        print(self)

    def para_lista_python(self):
        valores = []
        atual = self.head

        while atual:
            valores.append(atual.valor)
            atual = atual.proximo

        return valores

    def atualizar_dados(self, valores):
        atual = self.head

        for valor in valores:
            if atual:
                atual.valor = valor
                atual = atual.proximo

    def __str__(self):
        valores = []
        atual = self.head

        while atual:
            valores.append(str(atual.valor))
            atual = atual.proximo

        return " -> ".join(valores) + " -> None"

    def __len__(self):
        contador = 0
        atual = self.head

        while atual:
            contador += 1
            atual = atual.proximo

        return contador