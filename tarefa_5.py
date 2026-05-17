from trie import Trie
from utilidades import print_resultado_teste


palavras = ["car", "cart", "carro", "carta", "casa", "dog"]
trie = Trie()
for p in palavras:
    trie.insert(p)

print(f"Palavras no grafo: {palavras}\n")

print(f"TESTE - PREFIXO COM MAIS DE K PALAVRAS")
prefixo, k = "car", 2
resultado = trie.autocomplete(prefixo, k=k)
print(f"Sugestões para o prefixo '{prefixo}' com limite de {k}: {resultado}")
print(f"Retornou no máximo {k} sugestões: ", print_resultado_teste(len(resultado) == k))
print(f"Sugestões em ordem lexicográfica: ", print_resultado_teste(resultado == sorted(resultado)))

print(f"\nTESTE - PREFIXO COM MENOS DE K PALAVRAS")
prefixo, k = "cas", 5
resultado = trie.autocomplete(prefixo, k=k)
print(f"Sugestões para o prefixo '{prefixo}' com limite de {k}: {resultado}")
print(f"Retornou apenas as palavras existentes: ", print_resultado_teste(resultado == ["casa"]))

print(f"\nTESTE - PREFIXO INEXISTENTE")
prefixo, k = "xyz", 3
resultado = trie.autocomplete(prefixo, k=k)
print(f"Sugestões para o prefixo '{prefixo}' com limite de {k}: {resultado}")
print(f"Resultado vazio quando o prefixo não existe: ", print_resultado_teste(resultado == []))
