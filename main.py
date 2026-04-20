from lista import Lista
import algoritmos

def executar_teste(nome, func, valores):
    print(f"\n>>> Testando {nome}")
    l = Lista()
    for v in valores: l.add_valor(v)
    
    print("Original:", end=" ")
    l.imprime_lista()
    
    func(l)
    
    print("Ordenado:", end=" ")
    l.imprime_lista()
    print("-" * 30)

if __name__ == "__main__":
    dados = [170, 45, 75, 90, 802, 24, 2, 66]
    
    executar_teste("Merge Sort", algoritmos.merge_sort, dados)
    executar_teste("Quick Sort", algoritmos.quick_sort, dados)
    executar_teste("Counting Sort", algoritmos.counting_sort, dados)
    executar_teste("Radix Sort", algoritmos.radix_sort, dados)