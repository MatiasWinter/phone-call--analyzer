from typing import List, Dict

# Define tus tokens de protocolo:
GREETING = {"hola", "buenos", "buenas", "buen día", "buenas tardes", "buenas noches", "bienvenido", "bienvenida"}
IDENTIFICATION = {"con quién tengo el gusto", "me puede indicar su nombre", "cómo me llamo", "su nombre", "identificarse"}
FAREWELL = {"gracias por su tiempo", "que tenga un buen día", "hasta luego", "adiós", "gracias"}
FORBIDDEN = {"inútil", "tonto", "estúpido", "idiota", "burro"}

def analyze_protocol(text: str) -> Dict[str, bool]:
    """
    Revisa el texto completo de la llamada y devuelve:
      - saludo_ok
      - id_ok
      - no_forbidden (True si no detecta palabras prohibidas)
      - despedida_ok
    """
    txt = text.lower()
    return {
        "saludo_ok": any(tok in txt for tok in GREETING),
        "id_ok": any(phrase in txt for phrase in IDENTIFICATION),
        "no_forbidden": not any(tok in txt for tok in FORBIDDEN),
        "despedida_ok": any(phrase in txt for phrase in FAREWELL),
    }
