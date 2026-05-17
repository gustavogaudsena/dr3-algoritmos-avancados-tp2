from trie import Trie
from utilidades import print_resultado_teste


palavras = ["car", "cart", "carro", "casa", "dog"]
trie = Trie()
for p in palavras:
    trie.insert(p)

print(f"TESTE - LISTA COMPLETA A PARTIR DA RAIZ")
todas = trie._collect_words("")
print(f"palavras coletadas: {todas}")
print(f"palavras originais: {palavras}")
print(f"mesmo conjunto: ", print_resultado_teste(set(todas) == set(palavras)))
print(f"sem duplicações: ", print_resultado_teste(len(todas) == len(set(todas))))
print(f"sem perdas: ", print_resultado_teste(len(todas) == len(palavras)))

print(f"\nTESTE - LISTA A PARTIR DO PREFIXO 'car'")
do_prefixo = trie._collect_words("car")
esperado = ["car", "cart", "carro"]
print(f"palavras coletadas: {do_prefixo}")
print(f"palavras esperadas: {esperado}")
print(f"mesmo conjunto: ", print_resultado_teste(set(do_prefixo) == set(esperado)))
print(f"sem duplicações: ", print_resultado_teste(len(do_prefixo) == len(set(do_prefixo))))
