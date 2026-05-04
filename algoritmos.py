def merge_sort(lista_obj):
    def encontrar_meio(inicio):
        if not inicio:
            return inicio

        lento = inicio
        rapido = inicio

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

        primeira_parte = dividir_e_ordenar(inicio)
        segunda_parte = dividir_e_ordenar(inicio_segunda_parte)

        return juntar_ordenado(primeira_parte, segunda_parte)

    lista_obj.head = dividir_e_ordenar(lista_obj.head)


def quick_sort(lista_obj):
    def encontrar_cauda(no):
        while no and no.proximo:
            no = no.proximo

        return no

    def particionar(inicio, fim):
        pivo = fim
        atual = inicio
        anterior = None
        novo_inicio = None
        nova_cauda = pivo

        while atual != pivo:
            if atual.valor < pivo.valor:
                if not novo_inicio:
                    novo_inicio = atual

                anterior = atual
                atual = atual.proximo
            else:
                if anterior:
                    anterior.proximo = atual.proximo

                proximo = atual.proximo
                atual.proximo = None
                nova_cauda.proximo = atual
                nova_cauda = atual
                atual = proximo

        if not novo_inicio:
            novo_inicio = pivo

        return novo_inicio, nova_cauda

    def executar_quick(inicio, fim):
        if not inicio or inicio == fim:
            return inicio

        novo_inicio, nova_cauda = particionar(inicio, fim)

        if novo_inicio != fim:
            anterior_pivo = novo_inicio

            while anterior_pivo.proximo != fim:
                anterior_pivo = anterior_pivo.proximo

            anterior_pivo.proximo = None
            novo_inicio = executar_quick(novo_inicio, anterior_pivo)
            encontrar_cauda(novo_inicio).proximo = fim

        fim.proximo = executar_quick(fim.proximo, nova_cauda)

        return novo_inicio

    lista_obj.head = executar_quick(lista_obj.head, encontrar_cauda(lista_obj.head))


def counting_sort(lista_obj):
    dados = lista_obj.para_lista_python()

    if not dados:
        return

    if any(not isinstance(valor, int) for valor in dados):
        raise ValueError("Counting Sort aceita apenas valores inteiros.")

    if min(dados) < 0:
        raise ValueError("Counting Sort aceita apenas valores inteiros não negativos.")

    maior_valor = max(dados)
    contagem = [0] * (maior_valor + 1)

    for valor in dados:
        contagem[valor] += 1

    ordenado = []

    for valor, frequencia in enumerate(contagem):
        for _ in range(frequencia):
            ordenado.append(valor)

    lista_obj.atualizar_dados(ordenado)


def radix_sort(lista_obj):
    dados = lista_obj.para_lista_python()

    if not dados:
        return

    if any(not isinstance(valor, int) for valor in dados):
        raise ValueError("Radix Sort aceita apenas valores inteiros.")

    if min(dados) < 0:
        raise ValueError("Radix Sort aceita apenas valores inteiros não negativos.")

    def counting_sort_por_digito(valores, expoente):
        tamanho = len(valores)
        resultado = [0] * tamanho
        contagem = [0] * 10

        for valor in valores:
            indice = (valor // expoente) % 10
            contagem[indice] += 1

        for i in range(1, 10):
            contagem[i] += contagem[i - 1]

        for i in range(tamanho - 1, -1, -1):
            indice = (valores[i] // expoente) % 10
            resultado[contagem[indice] - 1] = valores[i]
            contagem[indice] -= 1

        for i in range(tamanho):
            valores[i] = resultado[i]

    maior_valor = max(dados)
    expoente = 1

    while maior_valor // expoente > 0:
        counting_sort_por_digito(dados, expoente)
        expoente *= 10

    lista_obj.atualizar_dados(dados)