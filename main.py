from lista import Lista
import algoritmos


def criar_lista(valores):
    lista = Lista()

    for valor in valores:
        lista.add_valor(valor)

    return lista


def mostrar_lista(titulo, lista):
    print(titulo)
    print(lista)


def testar_algoritmo(nome_algoritmo, funcao_algoritmo, valores):
    lista = criar_lista(valores)

    print("\n" + "=" * 60)
    print(f"Testando algoritmo: {nome_algoritmo}")
    print("=" * 60)

    mostrar_lista("Lista antes da ordenação:", lista)

    funcao_algoritmo(lista)

    mostrar_lista("Lista depois da ordenação:", lista)

    resultado_obtido = lista.para_lista_python()
    resultado_esperado = sorted(valores)

    if resultado_obtido == resultado_esperado:
        print("Resultado: algoritmo ordenou corretamente.")
    else:
        print("Resultado: algoritmo não ordenou corretamente.")
        print(f"Esperado: {resultado_esperado}")
        print(f"Obtido:   {resultado_obtido}")


if __name__ == "__main__":
    valores = [170, 45, 75, 90, 802, 24, 2, 66]

    print("\nAPRESENTAÇÃO DOS ALGORITMOS DE ORDENAÇÃO")
    print("Estrutura: Lista Simplesmente Encadeada")
    print("Foco principal: Merge Sort")

    testar_algoritmo("Merge Sort", algoritmos.merge_sort, valores)

    print("\n" + "#" * 60)
    print("Testando outros algoritmos")
    print("#" * 60)

    for nome in dir(algoritmos):
        if nome.endswith("_sort") and nome != "merge_sort":
            funcao = getattr(algoritmos, nome)

            if callable(funcao):
                nome_formatado = nome.replace("_", " ").title()
                testar_algoritmo(nome_formatado, funcao, valores)

    print("\nTestes finalizados.")