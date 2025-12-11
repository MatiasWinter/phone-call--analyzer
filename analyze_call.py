import os
from transcribe import transcribir
from tokenizer import tokenize, detect_lexemes
from sentiment import analyze_sentiment
from protocol import analyze_protocol

def analyze_file(path):
    texto = transcribir(path)
    print(f"\n---\nArchivo: {os.path.basename(path)}")
    print("Transcripción:", texto)

    # Tokenización y léxicos
    tokens = tokenize(texto)
    validos, unknown = detect_lexemes(tokens)
    print("\nTokens:", tokens)
    print("Válidos:", validos)
    if unknown:
        print("Desconocidos y sugerencias:")
        for t, s in unknown:
            print(f"  {t} → {s}")

    # Análisis de Sentimiento
    total, count_pos, count_neg, top_pos, wpos, top_neg, wneg = analyze_sentiment(validos)
    print("\n-- Sentimiento --")
    print(f"Puntaje total: {total}")
    print(f"Palabras positivas: {count_pos}")
    print(f"Palabras negativas: {count_neg}")
    print(f"Palabra más positiva: {top_pos} ({wpos:+})")
    print(f"Palabra más negativa: {top_neg} ({wneg:+})")

    # Verificación de Protocolo
    proto = analyze_protocol(texto)
    print("\n-- Protocolo de Atención --")
    print(f"Saludo inicial: {'OK' if proto['saludo_ok'] else 'Faltante'}")
    print(f"Identificación cliente: {'OK' if proto['id_ok'] else 'Faltante'}")
    print(f"Sin palabras prohibidas: {'OK' if proto['no_forbidden'] else 'Detectadas'}")
    print(f"Despedida amable: {'OK' if proto['despedida_ok'] else 'Faltante'}")
    print("---")

if __name__ == "__main__":
    carpeta = "audio"
    for fichero in os.listdir(carpeta):
        if fichero.lower().endswith(".wav"):
            analyze_file(os.path.join(carpeta, fichero))
