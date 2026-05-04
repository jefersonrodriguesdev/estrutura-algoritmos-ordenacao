def merge_sort(lista_obj):

    def encontrar_meio(inicio):
        if not inicio:
            return inicio
        lento = rapido = inicio
        while rapido.proximo and rapido.proximo.proximo:
            lento = lento.proximo
            rapido = rapido.proximo.proximo
        return lento

    def juntar_ordenado(lista1, lista2):
        if not lista1:
            return lista2
        if not lista2:
            return lista1
        if lista1.valor <= lista2.valor:
            resultado = lista1
            resultado.proximo = juntar_ordenado(lista1.proximo, lista2)
        else:
            resultado = lista2
            resultado.proximo = juntar_ordenado(lista1, lista2.proximo)
        return resultado

    def dividir_e_ordenar(inicio):
        if not inicio or not inicio.proximo:
            return inicio
        meio = encontrar_meio(inicio)
        inicio_segunda_parte = meio.proximo
        meio.proximo = None
        return juntar_ordenado(
            dividir_e_ordenar(inicio),
            dividir_e_ordenar(inicio_segunda_parte)
        )

    lista_obj.head = dividir_e_ordenar(lista_obj.head)