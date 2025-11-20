import string

class Tokeniser:
    def tokenise(self, text: str):
        text = text.lower()
        for p in string.punctuation:
            text = text.replace(p, "")

        return text.split()
    
    def count_tokens(self, tokens: list[str]) -> dict[str, int]:
        counts = {}
        for token in tokens:
            if token in counts:
                counts[token] += 1
            else:
                counts[token] = 1
        return counts

