def merge_sort(lista_obj):
    def get_meio(head):
        if not head: return head
        lento = rapido = head
        while rapido.proximo and rapido.proximo.proximo:
            lento = lento.proximo
            rapido = rapido.proximo.proximo
        return lento

    def sorted_merge(a, b):
        if not a: return b
        if not b: return a
        if a.valor <= b.valor:
            res = a
            res.proximo = sorted_merge(a.proximo, b)
        else:
            res = b
            res.proximo = sorted_merge(a, b.proximo)
        return res

    def executa_merge(h):
        if not h or not h.proximo: return h
        meio = get_meio(h)
        prox_meio = meio.proximo
        meio.proximo = None
        return sorted_merge(executa_merge(h), executa_merge(prox_meio))

    lista_obj.head = executa_merge(lista_obj.head)

def quick_sort(lista_obj):
    def get_cauda(n):
        while n and n.proximo: n = n.proximo
        return n

    def particionar(head, tail):
        pivot = tail
        atual = head
        ant = n_head = None
        tmp_tail = pivot
        while atual != pivot:
            if atual.valor < pivot.valor:
                if not n_head: n_head = atual
                ant = atual
                atual = atual.proximo
            else:
                if ant: ant.proximo = atual.proximo
                tmp = atual.proximo
                atual.proximo = None
                tmp_tail.proximo = atual
                tmp_tail = atual
                atual = tmp
        if not n_head: n_head = pivot
        return n_head, tmp_tail

    def executa_quick(head, tail):
        if not head or head == tail: return head
        n_head, n_tail = particionar(head, tail)
        if n_head != tail:
            tmp = n_head
            while tmp.proximo != tail: tmp = tmp.proximo
            tmp.proximo = None
            n_head = executa_quick(n_head, tmp)
            get_cauda(n_head).proximo = tail
        tail.proximo = executa_quick(tail.proximo, n_tail)
        return n_head

    lista_obj.head = executa_quick(lista_obj.head, get_cauda(lista_obj.head))

def counting_sort(lista_obj):
    dados = lista_obj.para_lista_python()
    if not dados: return
    max_v = max(dados)
    count = [0] * (max_v + 1)
    for v in dados: count[v] += 1
    ordenado = []
    for i, freq in enumerate(count):
        ordenado.extend([i] * freq)
    lista_obj.atualizar_dos_dados(ordenado)

def radix_sort(lista_obj):
    dados = lista_obj.para_lista_python()
    if not dados: return
    
    def c_sort(arr, exp):
        n, res, c = len(arr), [0] * len(arr), [0] * 10
        for v in arr: c[(v // exp) % 10] += 1
        for i in range(1, 10): c[i] += c[i-1]
        for i in range(n - 1, -1, -1):
            idx = (arr[i] // exp) % 10
            res[c[idx] - 1] = arr[i]
            c[idx] -= 1
        for i in range(n): arr[i] = res[i]

    max_v = max(dados)
    exp = 1
    while max_v // exp > 0:
        c_sort(dados, exp)
        exp *= 10
    lista_obj.atualizar_dos_dados(dados)