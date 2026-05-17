from trie import Trie
from utilidades import print_resultado_teste


trie = Trie()
trie.insert("car")
trie.insert("cart")
trie.insert("carro")

print(f"TESTE - PREFIXO QUE EXISTE")
print(f"starts_with('ca') retorna True: ", print_resultado_teste(trie.starts_with("ca") is True))
print(f"starts_with('carr') retorna True: ", print_resultado_teste(trie.starts_with("carr") is True))

print(f"\nTESTE - PREFIXO QUE NÃO EXISTE")
print(f"starts_with('dog') retorna False: ", print_resultado_teste(trie.starts_with("dog") is False))
print(f"starts_with('carz') retorna False: ", print_resultado_teste(trie.starts_with("carz") is False))

print(f"\nTESTE - PREFIXO QUE É PALAVRA COMPLETA")
print(f"starts_with('car') retorna True: ", print_resultado_teste(trie.starts_with("car") is True))
