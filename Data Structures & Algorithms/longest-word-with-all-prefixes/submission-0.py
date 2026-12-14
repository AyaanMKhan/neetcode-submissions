class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False
    
    def addWord(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.isWord = True
class Solution:
    def longestWord(self, words: list[str]) -> str:
        root = TrieNode()
        for w in words:
            root.addWord(w)
        

        answer = ""

        for word in words:
            if len(word) < len(answer) or (len(word) == len(answer) and word >= answer):
                continue
            cur = root
            valid = True
            for ch in word:
                cur = cur.children[ch]
                if not cur.isWord:
                    valid = False
                    break
                
            if valid:
                answer = word
        
        return answer
        