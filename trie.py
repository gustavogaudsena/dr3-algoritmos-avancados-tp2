class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        
class Trie:
    def __init__(self):
        self.root = TrieNode()
        
    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        
    def search(self, word: str) -> bool:
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end

    def starts_with(self, prefix: str) -> bool:
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True
    
    def _collect_words(self, prefix: str) -> list[str]:
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]
        return collect_words(node, prefix)
    
    def autocomplete(self, prefix: str, k: int = -1) -> list[str]:
        palavras = self._collect_words(prefix)
        palavras.sort()
        return palavras[:k]
    
    def autocorrect(self, word: str) -> str:
        if self.search(word):
            return word

        node = self.root
        prefix = ""
        for char in word:
            if char not in node.children:
                break
            node = node.children[char]
            prefix += char

        candidatos = collect_words(node, prefix)
        if not candidatos:
            return ""
        candidatos.sort()
        return candidatos[0]


def collect_words(node: TrieNode, prefix: str) -> list[str]:
    words = []
    if node.is_end:
        words.append(prefix)
    for char, child in node.children.items():
        words.extend(collect_words(child, prefix + char))
    return words
    