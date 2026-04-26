from lista import Lista
import algoritmos

if __name__ == "__main__":
    l = Lista()
    elementos = [170, 45, 75, 90, 802, 24, 2, 66]
    
    for e in elementos:
        l.add_valor(e)

    print(f"Lista Criada: {l}")
    print(f"Quantidade de elementos: {len(l)}") # Testa o __len__
    
    print("\nExecutando Merge Sort...")
    algoritmos.merge_sort(l)
    print(f"Resultado Final: {l}") # Testa o __str__

    # Teste de Erro (Validação)
    try:
        l.add_valor(-10)
    except ValueError as e:
        print(f"\nCaptura de erro esperada: {e}")