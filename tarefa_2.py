from trie import Trie
from utilidades import print_resultado_teste


print(f"TESTE - PALAVRA EXISTENTE")
trie = Trie()
trie.insert("car")
print(f"search('car') retorna True: ", print_resultado_teste(trie.search("car") is True))

print(f"\nTESTE - PALAVRA INEXISTENTE COM PREFIXO EXISTENTE")
trie = Trie()
trie.insert("car")
print(f"search('carro') retorna False: ", print_resultado_teste(trie.search("carro") is False))

print(f"\nTESTE - PREFIXO EXISTENTE QUE NÃO É PALAVRA")
trie = Trie()
trie.insert("car")
print(f"search('ca') retorna False: ", print_resultado_teste(trie.search("ca") is False))

print(f"\nTESTE - PALAVRA VAZIA")
trie = Trie()
trie.insert("car")
print(f"search('') retorna False: ", print_resultado_teste(trie.search("") is False))
