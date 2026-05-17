from trie import Trie
from utilidades import print_resultado_teste


palavras = ["carro", "carta", "carteira", "cartola", "casa", "casamento", "domingo", "soldado", "soldagem"]
trie = Trie()
for p in palavras:
    trie.insert(p)

print(f"Palavras no grafo: {palavras}\n")

print(f"TESTE - PALAVRA CORRETA EXISTENTE")
word = "carro"
resultado = trie.autocorrect(word)
print(f"Correção para '{word}': {resultado}")
print(f"Retornou a própria palavra: ", print_resultado_teste(resultado == "carro"))

print(f"\nTESTE - ERRO NO FINAL")
word = "carros"
resultado = trie.autocorrect(word)
print(f"Correção para '{word}': {resultado}")
print(f"Casou com o maior prefixo 'carro' e retornou 'carro': ", print_resultado_teste(resultado == "carro"))

print(f"\nTESTE - ERRO NO MEIO (DIVERGÊNCIA CEDO)")
word = "cazro"
resultado = trie.autocorrect(word)
print(f"Correção para '{word}': {resultado}")
print(f"Casou com o maior prefixo 'ca' e desempatou lexicograficamente: ", print_resultado_teste(resultado == "carro"))

print(f"\nTESTE - PREFIXO COMUM PEQUENO")
word = "doutor"
resultado = trie.autocorrect(word)
print(f"Correção para '{word}': {resultado}")
print(f"Casou com o maior prefixo 'do' e retornou 'domingo': ", print_resultado_teste(resultado == "domingo"))

print(f"\nTESTE - PALAVRA TOTALMENTE FORA DO VOCABULÁRIO")
word = "zebra"
resultado = trie.autocorrect(word)
print(f"Correção para '{word}': {resultado}")
print(f"Sem prefixo comum, retornou a menor palavra do grafo: ", print_resultado_teste(resultado == "carro"))

print(f"\nTESTE - EMPATE DE PREFIXO MÁXIMO")
word = "soldb"
resultado = trie.autocorrect(word)
print(f"Correção para '{word}': {resultado}")
print(f"'soldado' e 'soldagem' empatam no prefixo 'sold', desempate lexicográfico devolve 'soldado': ", print_resultado_teste(resultado == "soldado"))
