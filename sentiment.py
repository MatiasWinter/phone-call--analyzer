import csv
from typing import List, Tuple, Dict

# Carga la tabla de sentimientos
SENTIMENT_PATH = "sentiment.csv"
SCORES: Dict[str, int] = {}
with open(SENTIMENT_PATH, encoding="utf8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        # Normaliza a minúsculas
        SCORES[row["word"].strip().lower()] = int(row["weight"])

def analyze_sentiment(tokens: List[str]) -> Tuple[int, int, int, str, int, str, int]:
    """
    Dado un listado de tokens, devuelve:
      total_score: suma de todos los pesos
      count_pos: número de tokens con peso > 0
      count_neg: número de tokens con peso < 0
      top_pos_word: token con mayor peso (o '' si none)
      top_pos_weight: su peso
      top_neg_word: token con menor peso (o '' si none)
      top_neg_weight: su peso
    """
    total = 0
    pos = []
    neg = []
    for t in tokens:
        w = SCORES.get(t.lower(), 0)
        total += w
        if w > 0:
            pos.append((t, w))
        elif w < 0:
            neg.append((t, w))

    # encuentra el más fuerte
    top_pos = max(pos, key=lambda x: x[1]) if pos else ("", 0)
    top_neg = min(neg, key=lambda x: x[1]) if neg else ("", 0)

    return (
        total,
        len(pos),
        len(neg),
        top_pos[0],
        top_pos[1],
        top_neg[0],
        top_neg[1],
    )
