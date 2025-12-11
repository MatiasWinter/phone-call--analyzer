import os
from nltk.tokenize import word_tokenize
import Levenshtein

# 1) Carga vocabulario
VOCAB_PATH = "vocab.txt"
with open(VOCAB_PATH, encoding="utf8") as f:
    VOCAB = {w.strip().lower() for w in f if w.strip()}

def tokenize(text: str) -> list[str]:
    """Tokeniza y filtra solo palabras."""
    raw = word_tokenize(text, language="spanish")
    return [t for t in raw if t.isalpha()]

def suggest(token: str, vocab: set[str], n: int = 3) -> list[str]:
    """Devuelve las n palabras más cercanas por Levenshtein."""
    dist = [(w, Levenshtein.distance(token.lower(), w)) for w in vocab]
    dist.sort(key=lambda x: x[1])
    return [w for w,_ in dist[:n]]

def detect_lexemes(tokens: list[str]) -> tuple[list[str], list[tuple[str,list[str]]]]:
    """
    Separa tokens válidos de los desconocidos.
    Retorna (válidos, [(no_valido, [sugerencias])...]).
    """
    valid, unknown = [], []
    for t in tokens:
        if t.lower() in VOCAB:
            valid.append(t)
        else:
            unknown.append((t, suggest(t, VOCAB)))
    return valid, unknown

if __name__ == "__main__":
    ejemplo = "Hola, bienvenido al servicio de Atención al Cliente."
    tokens = tokenize(ejemplo)
    válidos, no_val = detect_lexemes(tokens)
    print("Tokens:", tokens)
    print("Válidos:", válidos)
    if no_val:
        print("Desconocidos y sugerencias:")
        for tok, s in no_val:
            print(f"  {tok}  →  {s}")
