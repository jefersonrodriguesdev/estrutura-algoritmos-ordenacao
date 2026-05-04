from nodo import Nodo

class Lista:
    def __init__(self):
        self.head = None

    def add_valor(self, valor):
        novo_no = Nodo(valor)
        if not self.head:
            self.head = novo_no
        else:
            atual = self.head
            while atual.proximo:
                atual = atual.proximo
            atual.proximo = novo_no

    def imprime_lista(self):
        if not self.head:
            print("Lista vazia.")
            return
        atual = self.head
        while atual:
            print(f"{atual.valor}", end=" -> ")
            atual = atual.proximo
        print("None")

    def para_lista_python(self):
        aux = []
        atual = self.head
        while atual:
            aux.append(atual.valor)
            atual = atual.proximo
        return aux

    def atualizar_dos_dados(self, lista_ordenada):
        atual = self.head
        for valor in lista_ordenada:
            if atual:
                atual.valor = valor
                atual = atual.proximo

    def __str__(self):
        atual = self.head
        valores = []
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