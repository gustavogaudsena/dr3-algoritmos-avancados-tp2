from trie import Trie
from utilidades import print_resultado_teste


print(f"TESTE - INSERÇÃO DE PALAVRA") 
trie = Trie()
palavra = "car"
trie.insert(palavra)
print(f"Palavra {palavra} foi inserida corretamente: ", print_resultado_teste(trie.root.children["c"].children["a"].children["r"].is_end is True))

print(f"\nTESTE - PALAVRA REPETIDA")
trie = Trie()
palavra = "car"
trie.insert(palavra)
trie.insert(palavra)
print(f"Palavra {palavra} continua marcada como fim de palavra: ", print_resultado_teste(trie.root.children["c"].children["a"].children["r"].is_end is True))
print(f"Nenhum filho extra criado após repetir {palavra}: ", print_resultado_teste(len(trie.root.children["c"].children["a"].children["r"].children) == 0))

print(f"\nTESTE - PALAVRAS COM PREFIXOS IGUAIS")
trie = Trie()
trie.insert("car")
trie.insert("cart")
trie.insert("carro")
print(f"Palavra car foi inserida corretamente: ", print_resultado_teste(trie.root.children["c"].children["a"].children["r"].is_end is True))
print(f"Palavra cart foi inserida corretamente: ", print_resultado_teste(trie.root.children["c"].children["a"].children["r"].children["t"].is_end is True))
print(f"Palavra carro foi inserida corretamente: ", print_resultado_teste(trie.root.children["c"].children["a"].children["r"].children["r"].children["o"].is_end is True))
